"""Three-role expert review pipeline for task packs (plan2.0).

Pure program parts (R1) live here: rubric loading, precheck, role JSON
parsing, score aggregation, decision table, and artifact/report writing.
The Hermes reviewer runner is added on top of these functions in R2.
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from taskpack import leak_check, validate_task

ROLES = ("domain_expert", "collab_designer", "evidence_auditor")
ROLE_LABELS = {
    "domain_expert": "学科专家",
    "collab_designer": "科研协作设计专家",
    "evidence_auditor": "证据审计专家",
}
DECISION_PRE_REJECT = "PRE_REJECT"
DECISION_ERROR = "ERROR"


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def load_rubric(path=None) -> dict:
    path = Path(path) if path else Path(__file__).resolve().parent / "review_rubric.json"
    rubric = json.loads(path.read_text(encoding="utf-8"))
    errors = validate_rubric(rubric)
    if errors:
        raise ValueError("invalid rubric: " + "; ".join(errors))
    return rubric


def validate_rubric(rubric: dict) -> list:
    errors = []
    roles = rubric.get("roles") if isinstance(rubric, dict) else None
    if not isinstance(roles, dict):
        return ["missing roles dict"]
    for role in ROLES:
        spec = roles.get(role)
        if not isinstance(spec, dict):
            errors.append(f"missing role: {role}")
            continue
        criteria = spec.get("criteria")
        if not isinstance(criteria, list) or not criteria:
            errors.append(f"{role}: missing criteria")
            continue
        ids = set()
        weight_sum = 0
        for c in criteria:
            cid = c.get("id")
            if not cid or cid in ids:
                errors.append(f"{role}: invalid or duplicate criterion id: {cid}")
            ids.add(cid)
            w = c.get("weight")
            if not isinstance(w, (int, float)) or w <= 0:
                errors.append(f"{role}.{cid}: weight must be positive number")
            else:
                weight_sum += w
            if not c.get("name"):
                errors.append(f"{role}.{cid}: missing name")
        if abs(weight_sum - 100) > 1e-6:
            errors.append(f"{role}: criteria weights sum to {weight_sum}, expected 100")
    thresholds = rubric.get("thresholds") or {}
    for key in ("regenerate_below", "human_review_total", "human_review_role_min"):
        val = thresholds.get(key)
        if not isinstance(val, (int, float)):
            errors.append(f"thresholds.{key} must be numeric")
    return errors


def precheck_task(task_dir) -> list:
    """Programmatic gate before spending reviewer calls. Returns errors ([] = ok)."""
    task_dir = Path(task_dir)
    errors = list(validate_task(task_dir))
    meta_path = task_dir / "task.json"
    if not meta_path.is_file():
        errors.append("missing task.json")
        meta = {}
    else:
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"task.json invalid: {exc}")
            meta = {}
    if meta.get("not_for_upload"):
        errors.append("task pack is marked not_for_upload (draft/smoke only)")

    # Placeholder scan over all small text files in the pack.
    for p in sorted(task_dir.rglob("*")):
        if not p.is_file() or p.stat().st_size > 2_000_000:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if "PLACEHOLDER" in text.upper():
            errors.append(f"placeholder content in {p.relative_to(task_dir).as_posix()}")

    provenance = ""
    prov_path = task_dir / "provenance.md"
    if prov_path.is_file():
        provenance = prov_path.read_text(encoding="utf-8")
    if prov_path.is_file():
        if "许可待核对" in provenance:
            errors.append("provenance license not verified: 许可待核对")
        elif "许可" not in provenance:
            errors.append("provenance missing license field")

    reference = ""
    ref_path = task_dir / "private" / "reference.md"
    if ref_path.is_file():
        reference = ref_path.read_text(encoding="utf-8").strip()
    if not reference:
        errors.append("private/reference.md is empty")

    # Answer leakage in public data only (reviewer may see private by design).
    for stage in (1, 2, 3):
        public = task_dir / "stages" / str(stage) / "public"
        if public.is_dir():
            for leak in leak_check(public, task_dir):
                errors.append(f"public leak: {leak}")
    return sorted(set(errors))


def _parse_json_object(text: str) -> dict:
    raw = (text or "").strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.S).strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        i, j = raw.find("{"), raw.rfind("}")
        if i != -1 and j > i:
            return json.loads(raw[i : j + 1])
        raise ValueError("reviewer did not return a JSON object")


def compute_role_score(scores: list, role_spec: dict) -> float:
    weights = {c["id"]: float(c["weight"]) for c in role_spec["criteria"]}
    total = 0.0
    for item in scores:
        total += weights[item["id"]] * (float(item["score"]) / 4.0)
    return round(total, 2)


def parse_role_json(text: str, role: str, rubric: dict) -> dict:
    if role not in ROLES:
        raise ValueError(f"unknown role: {role}")
    data = _parse_json_object(text)
    if not isinstance(data, dict):
        raise ValueError("reviewer JSON must be an object")
    if data.get("role") != role:
        raise ValueError(f"role mismatch: expected {role}, got {data.get('role')!r}")
    role_spec = rubric["roles"][role]
    expected = {c["id"] for c in role_spec["criteria"]}
    raw_scores = data.get("scores")
    if not isinstance(raw_scores, list):
        raise ValueError("scores must be a list")
    normalized = []
    seen = set()
    for item in raw_scores:
        if not isinstance(item, dict):
            raise ValueError("score item must be an object")
        cid = item.get("id")
        if cid not in expected:
            raise ValueError(f"unknown criterion: {cid!r}")
        if cid in seen:
            raise ValueError(f"duplicate criterion: {cid}")
        seen.add(cid)
        score = item.get("score")
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not (0 <= score <= 4):
            raise ValueError(f"{cid}: score must be a number in [0, 4]")
        reason = item.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{cid}: missing reason")
        evidence = item.get("evidence")
        if not isinstance(evidence, list) or not evidence or not all(isinstance(e, str) and e.strip() for e in evidence):
            raise ValueError(f"{cid}: evidence must be a non-empty list of strings")
        normalized.append({"id": cid, "score": score, "reason": reason.strip(), "evidence": [e.strip() for e in evidence]})
    missing = expected - seen
    if missing:
        raise ValueError(f"missing criteria: {sorted(missing)}")

    issues = data.get("critical_issues", [])
    if not isinstance(issues, list):
        raise ValueError("critical_issues must be a list")
    norm_issues = []
    for issue in issues:
        if not isinstance(issue, dict) or not str(issue.get("issue") or "").strip():
            raise ValueError("invalid critical issue")
        sev = issue.get("severity", "major")
        if sev not in ("blocker", "major", "minor"):
            raise ValueError(f"invalid issue severity: {sev}")
        norm_issues.append({
            "severity": sev,
            "issue": str(issue.get("issue")).strip(),
            "evidence": str(issue.get("evidence") or "").strip(),
            "suggested_fix": str(issue.get("suggested_fix") or "").strip(),
        })
    verdict = data.get("verdict")
    if verdict not in ("pass", "revise", "reject"):
        raise ValueError(f"invalid verdict: {verdict!r}")
    summary = data.get("summary")
    if not isinstance(summary, str) or not summary.strip():
        raise ValueError("missing summary")
    out = {
        "role": role,
        "scores": normalized,
        "role_score": compute_role_score(normalized, role_spec),
        "critical_issues": norm_issues,
        "verdict": verdict,
        "summary": summary.strip(),
    }
    for key in ("verification", "raw_role_score"):
        if key in data:
            out[key] = data[key]
    return out


def collect_blockers(results: dict) -> list:
    blockers = []
    for role in ROLES:
        res = results.get(role) or {}
        for issue in res.get("critical_issues", []):
            if issue.get("severity") == "blocker":
                blockers.append({
                    "role": role,
                    "issue": issue.get("issue", ""),
                    "evidence": issue.get("evidence", ""),
                    "suggested_fix": issue.get("suggested_fix", ""),
                })
    return blockers


def decide(total: float, role_scores: dict, blockers=None, thresholds=None) -> str:
    thresholds = thresholds or {}
    regenerate_below = float(thresholds.get("regenerate_below", 70))
    human_total = float(thresholds.get("human_review_total", 85))
    role_min = float(thresholds.get("human_review_role_min", 75))
    blockers = blockers or []
    if total < regenerate_below:
        return "REGENERATE"
    if blockers:
        return "REVISE"
    if total < human_total or min(role_scores.values()) < role_min:
        return "REVISE"
    return "HUMAN_REVIEW"


def aggregate_results(results: dict, rubric: dict, blockers=None) -> dict:
    missing = [r for r in ROLES if r not in results or not isinstance(results[r], dict)]
    if missing:
        raise ValueError(f"missing reviewer results: {missing}")
    role_scores = {role: float(results[role]["role_score"]) for role in ROLES}
    total = round(sum(role_scores.values()) / len(ROLES), 2)
    all_blockers = list(blockers or [])
    if not all_blockers:
        all_blockers = collect_blockers(results)
    decision = decide(total, role_scores, all_blockers, rubric.get("thresholds"))
    return {
        "role_scores": role_scores,
        "total": total,
        "min_role": round(min(role_scores.values()), 2),
        "blockers": all_blockers,
        "decision": decision,
    }


def build_manifest(
    task_id: str,
    review_id: str,
    round_no: int,
    rubric: dict,
    role_results=None,
    precheck_errors=None,
    models=None,
    sessions=None,
    status=None,
    extra=None,
) -> dict:
    manifest = {
        "review_id": review_id,
        "task_id": task_id,
        "round": int(round_no),
        "rubric_version": rubric.get("version"),
        "created_at": now_iso(),
        "completed_at": None,
        "models": models or {},
        "sessions": sessions or {},
        "precheck_errors": list(precheck_errors or []),
        "roles": {},
        "role_scores": {},
        "total": None,
        "min_role": None,
        "blockers": [],
        "decision": None,
        "human_decision": None,
        "approved_for_roll": False,
        "status": status or "running",
    }
    if extra:
        manifest.update(extra)
    if manifest["precheck_errors"]:
        manifest["status"] = "pre_reject"
        manifest["decision"] = DECISION_PRE_REJECT
        manifest["completed_at"] = now_iso()
        return manifest
    if role_results is not None:
        agg = aggregate_results(role_results, rubric)
        manifest["roles"] = role_results
        manifest["role_scores"] = agg["role_scores"]
        manifest["total"] = agg["total"]
        manifest["min_role"] = agg["min_role"]
        manifest["blockers"] = agg["blockers"]
        manifest["decision"] = agg["decision"]
        manifest["status"] = "complete"
        manifest["completed_at"] = now_iso()
    return manifest


def build_review_report(manifest: dict, rubric: dict) -> str:
    lines = [
        f"# 题包评审报告：{manifest.get('task_id')} / {manifest.get('review_id')}",
        "",
        f"- 轮次：r{manifest.get('round')} · 状态：`{manifest.get('status')}` · 决定：`{manifest.get('decision')}`",
        f"- Rubric：{manifest.get('rubric_version')} · 创建：{manifest.get('created_at')} · 完成：{manifest.get('completed_at')}",
        f"- 人工决定：`{(manifest.get('human_decision') or {}).get('decision', '待定')}` · approved_for_roll：`{manifest.get('approved_for_roll')}`",
        "",
    ]
    if manifest.get("precheck_errors"):
        lines += ["## 程序前置检查", ""]
        for err in manifest["precheck_errors"]:
            lines.append(f"- ❌ {err}")
        lines.append("")
    if manifest.get("decision") == DECISION_ERROR:
        lines += ["## 评审错误", "", f"- {manifest.get('error', 'unknown error')}", ""]
    if manifest.get("roles"):
        lines += ["## 角色分数", "", "| 角色 | 分数 | verdict | 摘要 |", "| --- | ---: | --- | --- |"]
        for role in ROLES:
            res = manifest["roles"].get(role) or {}
            lines.append(
                f"| {ROLE_LABELS[role]} | {manifest.get('role_scores', {}).get(role, '-')} | "
                f"{res.get('verdict', '-')} | {str(res.get('summary', '')).replace('|', '/')[:180]} |"
            )
        lines += ["", f"- **总分：{manifest.get('total')} / 100**（三角色等权平均，最低角色 {manifest.get('min_role')}）", ""]
        for role in ROLES:
            res = manifest["roles"].get(role) or {}
            spec = rubric["roles"][role]
            labels = {c["id"]: c["name"] for c in spec["criteria"]}
            lines += [f"### {ROLE_LABELS[role]}（{role}）", ""]
            lines += ["| 条目 | 权重 | 分数 | 理由 | 证据 |", "| --- | ---: | ---: | --- | --- |"]
            for item in res.get("scores", []):
                cid = item.get("id")
                weight = next((c["weight"] for c in spec["criteria"] if c["id"] == cid), "")
                reason = str(item.get("reason", "")).replace("|", "/").replace("\n", " ")
                ev = "; ".join(item.get("evidence", [])).replace("|", "/")
                lines.append(f"| {labels.get(cid, cid)} | {weight} | {item.get('score')} | {reason} | {ev} |")
            lines.append("")
            issues = res.get("critical_issues") or []
            if issues:
                lines += ["关键问题："]
                for issue in issues:
                    lines.append(f"- [{issue.get('severity')}] {issue.get('issue')}（证据：{issue.get('evidence') or '无'}；建议：{issue.get('suggested_fix') or '无'}）")
                lines.append("")
            if role == "evidence_auditor" and res.get("verification"):
                lines += ["证据审计验证记录：", "", "```json", json.dumps(res["verification"], ensure_ascii=False, indent=2), "```", ""]
    lines += ["## Blockers", ""]
    if manifest.get("blockers"):
        for b in manifest["blockers"]:
            lines.append(f"- [{b.get('role', '?')}] {b.get('issue', '')}（{b.get('evidence', '')}）")
    else:
        lines.append("- 无")
    lines += ["", "## 评审会话", ""]
    sessions = manifest.get("sessions") or {}
    if sessions:
        for role in ROLES:
            lines.append(f"- {ROLE_LABELS[role]}：`{sessions.get(role)}`")
    else:
        lines.append("- 尚无")
    models = manifest.get("models") or {}
    if models:
        lines.append("")
        for role in ROLES:
            m = models.get(role) or {}
            if m:
                lines.append(f"- {ROLE_LABELS[role]} 模型：{m.get('provider', '?')}/{m.get('model', '?')}")
    if manifest.get("human_decision"):
        hd = manifest["human_decision"]
        lines += ["", "## 人工决定", "", f"- 决定：`{hd.get('decision')}`", f"- 备注：{hd.get('note', '')}", f"- 时间：{hd.get('at', '')}"]
    lines += ["", "## 决定口径", "", "- 总分 <70 → REGENERATE；总分 ≥70 但 <85 或任一角色 <75 → REVISE；总分 ≥85 且三角色 ≥75 且无 blocker → HUMAN_REVIEW。", "- 任何 blocker 都不得进入人工复审；人工 approve 前 `approved_for_roll` 保持 false。"]
    return "\n".join(lines).rstrip() + "\n"


def write_review_artifacts(review_dir, manifest: dict, rubric: dict) -> Path:
    review_dir = Path(review_dir)
    review_dir.mkdir(parents=True, exist_ok=True)
    roles_dir = review_dir / "roles"
    roles_dir.mkdir(exist_ok=True)
    for role, res in (manifest.get("roles") or {}).items():
        (roles_dir / f"{role}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    verdict = {
        "review_id": manifest.get("review_id"),
        "task_id": manifest.get("task_id"),
        "round": manifest.get("round"),
        "status": manifest.get("status"),
        "total": manifest.get("total"),
        "role_scores": manifest.get("role_scores"),
        "min_role": manifest.get("min_role"),
        "blockers": manifest.get("blockers"),
        "decision": manifest.get("decision"),
        "human_decision": manifest.get("human_decision"),
        "approved_for_roll": manifest.get("approved_for_roll"),
    }
    (review_dir / "verdict.json").write_text(json.dumps(verdict, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (review_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (review_dir / "report.md").write_text(build_review_report(manifest, rubric), encoding="utf-8")
    return review_dir


def next_review_id(task_id: str, reviews_root, now=None) -> tuple:
    reviews_root = Path(reviews_root)
    task_root = reviews_root / task_id
    max_round = 0
    if task_root.is_dir():
        for p in task_root.iterdir():
            m = re.search(r"-r(\d+)$", p.name)
            if p.is_dir() and m:
                max_round = max(max_round, int(m.group(1)))
    round_no = max_round + 1
    stamp = (now or datetime.now()).strftime("%Y%m%d-%H%M")
    return f"{stamp}-{task_id}-r{round_no}", round_no
