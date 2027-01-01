"""Full run validator (M4): session, inputs, deliverables, secrets, leaks, snapshot policy."""
from __future__ import annotations

import json
import os
import re
import sqlite3
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

from taskpack import leak_check, _is_dependency_path

BANNED = {"继续", "好的", "谢谢", "再试一下", "可以", "再来", "继续跑"}
REQUIRED_FIELDS = [
    "run_id", "task_id", "status", "stage", "turns", "researcher_session_id",
    "scientist_session_id", "models", "created_at", "updated_at", "files",
    "validation", "receipt",
]
SECRET_PATTERNS = [
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("openai_key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("generic_secret", re.compile(r"(?i)\b(?:api[_-]?key|token|password|passwd|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone_cn", re.compile(r"(?<![\d.])1[3-9]\d{9}(?![\d.])")),
]
TRAINING_DIRS = {"checkpoints", "datasets", "artifacts", "runs"}


def _load_session_messages(session_id, db_path=None):
    if not session_id:
        return []
    db_path = Path(db_path) if db_path else Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes")) / "state.db"
    if not db_path.exists():
        return []
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "select role, content from messages where session_id=? order by id", (session_id,)
        ).fetchall()
    finally:
        conn.close()
    return [dict(r) for r in rows]


def _is_concrete_user_message(msg):
    text = (msg or "").strip()
    if len(text) < 10 or text.rstrip("。.!！ ") in BANNED:
        return False
    if re.search(r"\d", text):
        return True
    if re.search(r"[A-Za-z0-9_\-/]+\.(csv|md|py|json|xlsx|pdf)", text, re.I):
        return True
    return any(word in text for word in ("分析", "比较", "检查", "计算", "验证", "解释", "报告", "评估", "设计"))


def _text_files(workspace):
    for p in workspace.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(workspace)
        if _is_dependency_path(rel):
            continue
        if p.stat().st_size <= 2_000_000:
            try:
                yield p, p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue


def _find_report(workspace):
    exact = workspace / "submission" / "report.md"
    if exact.is_file():
        return exact
    candidates = []
    for p in workspace.rglob("*.md"):
        if not p.is_file():
            continue
        rel = p.relative_to(workspace)
        if _is_dependency_path(rel):
            continue
        if "report" in p.name.lower():
            candidates.append(p)
    candidates.sort(key=lambda p: (0 if "submission" in p.relative_to(workspace).parts else 1, str(p)))
    return candidates[0] if candidates else exact


def _find_evidence(workspace):
    files = []
    for p in workspace.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".csv", ".json"):
            continue
        rel = p.relative_to(workspace)
        if _is_dependency_path(rel) or "data" in rel.parts:
            continue
        files.append(p)
    return sorted(files)


def _snapshot_check(workspace):
    ws = workspace.resolve()
    home = Path.home().resolve()
    problems = []
    if ws == home or ws in home.parents:
        problems.append("workspace is home or home parent")
    if ws.name.lower() in TRAINING_DIRS:
        problems.append("workspace dir name looks like training artifacts")
    if any(p.name.startswith("events.out.tfevents.") for p in ws.rglob("*")):
        problems.append("tfevents file present")
    repos = [p for p in ws.rglob(".git") if p.is_dir()]
    if len(repos) >= 2:
        problems.append(f"{len(repos)} nested git repos")
    size = sum(p.stat().st_size for p in ws.rglob("*") if p.is_file())
    if size > 30 * 1024 ** 3:
        problems.append("workspace larger than 30GiB")
    return problems


def validate_run(run_dir, task_dir=None, root=None, db_path=None, write=True):
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    checks = []

    def add(name, passed, detail=""):
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    missing = [f for f in REQUIRED_FIELDS if f not in manifest]
    add("manifest_fields", not missing, f"missing: {missing}" if missing else "")

    turns = int(manifest.get("turns") or 0)
    add("status_done", manifest.get("status") == "done", f"status={manifest.get('status')}")
    add("turn_limit", 0 < turns <= 40, f"turns={turns}")
    stage_ok = manifest.get("stage") == 3 and manifest.get("stop_reason") in ("stop", "all_stages")
    add("stage_complete", stage_ok, f"stage={manifest.get('stage')} stop_reason={manifest.get('stop_reason')}")

    # session + user input validity
    messages = _load_session_messages(manifest.get("researcher_session_id"), db_path=db_path)
    user_messages = [m.get("content") or "" for m in messages if m.get("role") == "user"]
    add("session_exists", bool(messages), f"messages={len(messages)} session={manifest.get('researcher_session_id')}")
    if messages:
        add("turn_message_alignment", len(user_messages) == turns, f"user_messages={len(user_messages)} turns={turns}")
        bad = [u[:60] for u in user_messages if u.strip().rstrip("。.!！ ") in BANNED or len(u.strip()) < 10]
        add("user_inputs_not_empty_or_banned", not bad, "; ".join(bad))
        weak = [u[:60] for u in user_messages if not _is_concrete_user_message(u)]
        add("user_inputs_concrete", not weak, "; ".join(weak))
        dup = []
        for i in range(1, len(user_messages)):
            if SequenceMatcher(None, user_messages[i], user_messages[i - 1]).ratio() >= 0.95:
                dup.append(f"turn {i}/{i + 1}")
        add("user_inputs_not_duplicate", not dup, ", ".join(dup))
    else:
        add("turn_message_alignment", False, "no session messages")
        add("user_inputs_not_empty_or_banned", False, "no session messages")
        add("user_inputs_concrete", False, "no session messages")
        add("user_inputs_not_duplicate", False, "no session messages")

    workspace = run_dir / "workspace"
    report = _find_report(workspace)
    add("deliverable_report", report.is_file(), str(report.relative_to(workspace)) if report.is_file() else "missing report.md")

    evidence_files = _find_evidence(workspace)
    add("deliverable_evidence", bool(evidence_files), f"{len(evidence_files)} evidence file(s)")

    code_files = [p for p in workspace.rglob("*") if p.is_file() and p.suffix.lower() in (".py", ".r", ".jl", ".ipynb") and not _is_dependency_path(p.relative_to(workspace))] if workspace.is_dir() else []
    add("deliverable_code", bool(code_files), f"{len(code_files)} code file(s)")

    # secrets + leaks
    hits = []
    if workspace.is_dir():
        for p, text in _text_files(workspace):
            for label, pat in SECRET_PATTERNS:
                if pat.search(text):
                    hits.append(f"{label} in {p.relative_to(workspace)}")
    add("sensitive_scan", not hits, "; ".join(sorted(set(hits))))

    if task_dir is None and root is not None:
        cand = Path(root) / "tasks" / str(manifest.get("task_id"))
        task_dir = cand if cand.is_dir() else None
    if task_dir is not None:
        leaks = leak_check(workspace, task_dir)
        add("answer_leak", not leaks, "; ".join(leaks))
    else:
        add("answer_leak", True, "task pack not found; skipped")

    if workspace.is_dir():
        problems = _snapshot_check(workspace)
        add("snapshot_policy", not problems, "; ".join(problems))
    else:
        add("snapshot_policy", False, "workspace missing")

    passed = all(c["passed"] for c in checks)
    result = {
        "run_id": manifest.get("run_id"),
        "passed": passed,
        "checks": checks,
        "validated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    if write:
        (run_dir / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        manifest["validation"] = {"passed": passed, "failed": [c["name"] for c in checks if not c["passed"]]}
        (run_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def validate_workspace(workspace):
    """Validate an external workspace (no manifest), e.g. a hand-made lane output."""
    workspace = Path(workspace)
    checks = []

    def add(name, passed, detail=""):
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    if not workspace.is_dir():
        add("workspace_exists", False, str(workspace))
        return {"passed": False, "checks": checks}
    add("workspace_exists", True, str(workspace))
    report = _find_report(workspace)
    add("deliverable_report", report.is_file(), str(report.relative_to(workspace)) if report.is_file() else "missing")
    evidence_files = _find_evidence(workspace)
    add("deliverable_evidence", bool(evidence_files), f"{len(evidence_files)} evidence file(s)")
    code_files = [p for p in workspace.rglob("*") if p.is_file() and p.suffix.lower() in (".py", ".r", ".jl", ".ipynb") and not _is_dependency_path(p.relative_to(workspace))]
    add("deliverable_code", bool(code_files), f"{len(code_files)} code file(s)")
    hits = []
    for p, text in _text_files(workspace):
        for label, pat in SECRET_PATTERNS:
            if pat.search(text):
                hits.append(f"{label} in {p.relative_to(workspace)}")
    add("sensitive_scan", not hits, "; ".join(sorted(set(hits))))
    problems = _snapshot_check(workspace)
    add("snapshot_policy", not problems, "; ".join(problems))
    return {"passed": all(c["passed"] for c in checks), "checks": checks}
