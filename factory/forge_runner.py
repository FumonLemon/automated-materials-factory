"""Minimal Task Forge runner (F2): source manifest, analyst/architect role calls.

Runs one role at a time in independent Hermes sessions, records session ids and
logs, and fails closed if required artifacts are missing.
"""
from __future__ import annotations

import json
import os
import shutil
import time
from datetime import datetime
from pathlib import Path

from hermes_agents import _model_args, _run_hermes, _split_session
from taskpack import validate_task

ROLE_ORDER = ("analyst", "architect", "solver", "auditor")
ROLE_PROMPTS = {
    "analyst": "forge_analyst.md",
    "architect": "forge_architect.md",
    "solver": "forge_solver.md",
    "auditor": "forge_auditor.md",
}
ROLE_ARTIFACTS = {
    "analyst": ("evidence_ledger.md", "evidence/analyze.py"),
    "architect": ("candidate_questions.md", "design_rationale.md", "task_candidate/task.md", "task_candidate/private/reference.md", "task_candidate/acceptance.md", "task_candidate/provenance.md"),
}


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def _root(root=None) -> Path:
    return Path(root) if root else Path(__file__).resolve().parent


def _config(root, config=None):
    if config:
        return config
    return json.loads((Path(root) / "config.json").read_text(encoding="utf-8"))


def _limits(root):
    p = Path(root) / "forge_rubric.json"
    if p.is_file():
        data = json.loads(p.read_text(encoding="utf-8"))
        return data.get("forge_limits", {})
    return {}


def source_dir(source_id, root=None) -> Path:
    return _root(root) / "forge" / source_id


def load_manifest(source_id, root=None):
    p = source_dir(source_id, root) / "forge_manifest.json"
    if not p.is_file():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def save_manifest(source_id, manifest, root=None):
    manifest["updated_at"] = now_iso()
    p = source_dir(source_id, root) / "forge_manifest.json"
    p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def init_source(source_id, root=None, config=None):
    root = _root(root)
    sdir = source_dir(source_id, root)
    existing = load_manifest(source_id, root)
    if existing is not None:
        return sdir, existing
    sdir.mkdir(parents=True, exist_ok=True)
    (sdir / "logs").mkdir(exist_ok=True)
    (sdir / "evidence").mkdir(exist_ok=True)
    if not (sdir / "source_data").is_dir():
        (sdir / "source_data").mkdir(exist_ok=True)
    manifest = {
        "source_id": source_id,
        "status": "initialized",
        "created_at": now_iso(),
        "updated_at": now_iso(),
        "limits": _limits(root),
        "roles": {},
        "candidate_dir": str(sdir / "task_candidate"),
        "review_id": None,
    }
    save_manifest(source_id, manifest, root)
    return sdir, manifest


def _role_query(role, root, sdir):
    prompt_path = root / "prompts" / ROLE_PROMPTS[role]
    prompt = prompt_path.read_text(encoding="utf-8") if prompt_path.is_file() else ""
    files = sorted(p.relative_to(sdir).as_posix() for p in (sdir / "source_data").rglob("*") if p.is_file()) if (sdir / "source_data").is_dir() else []
    lines = [prompt.rstrip(), "", "## 当前数据源文件", f"- source_id: {sdir.name}", "- `source_card.md`" if (sdir / "source_card.md").is_file() else "- （尚无 source_card.md）"]
    for f in files:
        lines.append(f"- `source_data/{f}`")
    lines += [
        "",
        "## 硬约束",
        "- 只使用真实数据；禁止 `PLACEHOLDER`；不编造数值。",
        "- 所有文件写当前工作目录下的约定路径；不要修改 source_data/。",
        "- 完成后只输出简短总结。",
    ]
    return "\n".join(lines) + "\n"


def _check_artifacts(sdir, role):
    # Tolerate the analyst writing the ledger under evidence/; normalize to root.
    if role == "analyst":
        nested = sdir / "evidence" / "evidence_ledger.md"
        root_ledger = sdir / "evidence_ledger.md"
        if nested.is_file() and not root_ledger.exists():
            shutil.copy2(nested, root_ledger)
    missing = [rel for rel in ROLE_ARTIFACTS.get(role, ()) if not (sdir / rel).is_file() or (sdir / rel).stat().st_size == 0]
    if missing:
        return [f"missing {m}" for m in missing]
    if role == "architect":
        errors = validate_task(sdir / "task_candidate")
        if errors:
            return [f"validate_task: {e}" for e in errors]
    return []


def run_role(source_id, role, root=None, config=None, timeout=None, runner_fn=None):
    if role not in ("analyst", "architect"):
        raise ValueError(f"role {role} is implemented in F3, not F2")
    root = _root(root)
    config = _config(root, config)
    sdir, manifest = init_source(source_id, root, config=config)
    if not (sdir / "source_data").is_dir() or not any((sdir / "source_data").rglob("*")):
        raise ValueError(f"source_data is empty for {source_id}")
    manifest["status"] = f"{role}_running"
    manifest.setdefault("roles", {})[role] = {"role": role, "status": "running", "started_at": now_iso()}
    save_manifest(source_id, manifest, root)
    logs = sdir / "logs"
    qpath = logs / f"{role}_query.txt"
    qpath.write_text(_role_query(role, root, sdir), encoding="utf-8")
    model_cfg = (config.get("models") or {}).get("researcher") or config.get("models", {}).get("scientist") or {}
    timeout = int(timeout or config.get("timeouts", {}).get("researcher", 600))
    started = time.time()
    try:
        if runner_fn is not None:
            stdout, stderr = runner_fn(role, qpath.read_text(encoding="utf-8"), sdir)
        else:
            args = ["chat", "-t", "file,terminal", "--in", str(sdir), *_model_args(model_cfg), "--query-file", str(qpath), "-Q", "--max-turns", "30"]
            stdout, stderr = _run_hermes(args, cwd=sdir, timeout=timeout)
        sid, reply = _split_session(stdout or "", stderr or "")
        (logs / f"{role}_stdout.txt").write_text(stdout or "", encoding="utf-8")
        (logs / f"{role}_stderr.txt").write_text(stderr or "", encoding="utf-8")
        (logs / f"{role}_reply.txt").write_text(reply or "", encoding="utf-8")
        errors = _check_artifacts(sdir, role)
        if errors:
            raise RuntimeError("; ".join(errors))
        manifest["roles"][role] = {
            "role": role, "status": "complete", "session_id": sid,
            "model": model_cfg, "elapsed_seconds": round(time.time() - started, 1),
            "started_at": manifest["roles"][role]["started_at"], "completed_at": now_iso(),
        }
        manifest["status"] = f"{role}_done"
        save_manifest(source_id, manifest, root)
        return manifest["roles"][role]
    except Exception as exc:  # noqa: BLE001
        manifest["roles"][role] = {
            "role": role, "status": "failed", "session_id": None, "error": str(exc),
            "started_at": manifest["roles"].get(role, {}).get("started_at"), "completed_at": now_iso(),
        }
        manifest["status"] = "failed"
        manifest["error"] = str(exc)
        save_manifest(source_id, manifest, root)
        raise


def run_forge(source_id, root=None, config=None, roles=("analyst", "architect"), timeout=None):
    root = _root(root)
    config = _config(root, config)
    init_source(source_id, root, config=config)
    result = {}
    for role in roles:
        result[role] = run_role(source_id, role, root=root, config=config, timeout=timeout)
    return result
