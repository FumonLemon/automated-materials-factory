"""Batch queue, retry, and cross-run quality stats."""
from __future__ import annotations

import json
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

import orchestrator as core
from runner import run_one
from validator import validate_run


def _user_messages(run_dir):
    path = Path(run_dir) / "logs" / "transcript.jsonl"
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("event") == "turn" and e.get("user_message"):
            out.append(e["user_message"])
    return out


def batch_run(task_ids, root, config: dict, workers: int = 1, max_turns=None, backend: str = "hermes", sync: bool = True):
    root = Path(root)
    config = dict(config)
    batches_dir = root / "batches"
    batches_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M")
    batch_id = f"{stamp}-batch"
    n = 2
    while (batches_dir / batch_id).exists():
        batch_id = f"{stamp}-batch-{n}"
        n += 1
    batch_dir = batches_dir / batch_id
    batch_dir.mkdir(parents=True)

    entries = []
    lock = threading.Lock()

    def work(tid):
        run_dir, manifest, error = run_one(tid, root, config, max_turns=max_turns, backend=backend)
        entry = {
            "task_id": tid,
            "run_id": manifest.get("run_id") if run_dir else None,
            "run_dir": str(run_dir) if run_dir else None,
            "status": manifest.get("status", "failed"),
            "turns": manifest.get("turns"),
            "stage": manifest.get("stage"),
            "researcher_session_id": manifest.get("researcher_session_id"),
            "error": error or manifest.get("error"),
            "validation_passed": None,
        }
        with lock:
            entries.append(entry)
        return entry

    with ThreadPoolExecutor(max_workers=max(1, int(workers))) as pool:
        list(pool.map(work, task_ids))

    # keep original task order
    by_key = {}
    for e in entries:
        by_key.setdefault((e["task_id"], e["run_id"]), e)
    ordered = []
    for tid in task_ids:
        match = next((e for e in entries if e["task_id"] == tid and e not in ordered), None)
        if match is not None:
            ordered.append(match)
    entries = ordered

    for e in entries:
        if e["run_id"]:
            try:
                validation = validate_run(Path(e["run_dir"]), root=root)
                e["validation_passed"] = validation["passed"]
                e["validation_failed"] = [c["name"] for c in validation["checks"] if not c["passed"]]
            except Exception as exc:  # noqa: BLE001
                e["validation_passed"] = False
                e["validation_failed"] = [f"validation_error: {exc}"]

    # cross-run duplicate user messages
    msgs = []
    for e in entries:
        if e["run_dir"]:
            for i, m in enumerate(_user_messages(e["run_dir"]), 1):
                msgs.append((e["run_id"], i, m))
    similar_pairs = []
    for i in range(len(msgs)):
        for j in range(i + 1, len(msgs)):
            if msgs[i][0] == msgs[j][0]:
                continue
            ratio = SequenceMatcher(None, msgs[i][2], msgs[j][2]).ratio()
            if ratio >= 0.90:
                similar_pairs.append(
                    {"a": f"{msgs[i][0]}#{msgs[i][1]}", "b": f"{msgs[j][0]}#{msgs[j][1]}", "ratio": round(ratio, 3)}
                )

    runs = [e for e in entries if e["run_id"]]
    done = [e for e in entries if e["status"] == "done"]
    failed = [e for e in entries if e["status"] != "done"]
    passed = [e for e in entries if e["validation_passed"] is True]
    turns = [e["turns"] for e in done if isinstance(e.get("turns"), int)]
    stats = {
        "batch_id": batch_id,
        "created_at": core.now_iso(),
        "backend": backend,
        "workers": int(workers),
        "max_turns": max_turns if max_turns is not None else int(config.get("max_turns", 40)),
        "total": len(entries),
        "done": len(done),
        "failed": len(failed),
        "validation_passed": len(passed),
        "validation_pass_rate": round(len(passed) / len(entries), 3) if entries else 0,
        "avg_turns": round(sum(turns) / len(turns), 2) if turns else None,
        "similar_pairs": len(similar_pairs),
        "similar_pair_examples": similar_pairs[:10],
        "failure_reasons": [{"task_id": e["task_id"], "run_id": e["run_id"], "error": e["error"]} for e in failed],
    }
    batch = {"batch_id": batch_id, "stats": stats, "runs": entries}
    (batch_dir / "batch.json").write_text(json.dumps(batch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # report
    lines = [
        f"# 批量运行报告：{batch_id}",
        "",
        f"- 后端：`{backend}` · workers={workers} · max_turns={stats['max_turns']}",
        f"- 总数 {stats['total']} · done {stats['done']} · failed {stats['failed']} · 校验通过 {stats['validation_passed']}（{stats['validation_pass_rate']:.0%}） · 平均轮次 {stats['avg_turns']}",
        f"- 跨 run 相似用户消息对（≥0.90）：{stats['similar_pairs']}",
        "",
        "## 运行明细",
        "",
        "| task | run_id | status | turns | stage | validation | researcher_session | 错误 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for e in entries:
        val = "PASS" if e["validation_passed"] else ("FAIL" if e["validation_passed"] is False else "-")
        err = (e.get("error") or "")[:120].replace("|", "/")
        lines.append(
            f"| {e['task_id']} | {e['run_id'] or '-'} | {e['status']} | {e.get('turns') or '-'} | {e.get('stage') or '-'} | {val} | {e.get('researcher_session_id') or '-'} | {err} |"
        )
    if failed:
        lines += ["", "## 失败原因", ""]
        for e in failed:
            lines.append(f"- `{e['task_id']}` / `{e['run_id'] or '-'}`：{e.get('error')}")
    if similar_pairs:
        lines += ["", "## 跨 run 相似消息", ""]
        for p in similar_pairs[:10]:
            lines.append(f"- {p['a']} ↔ {p['b']}（相似度 {p['ratio']}）")
    report_text = "\n".join(lines).rstrip() + "\n"
    (batch_dir / "batch_report.md").write_text(report_text, encoding="utf-8")

    sync_path = None
    if sync:
        obsidian_dir = root.parent / "自动化材料工厂" / "汇报" / "运行记录"
        obsidian_dir.mkdir(parents=True, exist_ok=True)
        date = datetime.now().strftime("%Y-%m-%d")
        sync_path = obsidian_dir / f"批量-{date}.md"
        sync_path.write_text(report_text, encoding="utf-8")

    return batch_dir, batch, sync_path


def retry_run(run_id, root, config: dict, max_turns=None, backend=None):
    root = Path(root)
    runs_dir = Path(config.get("runs_dir", "runs"))
    if not runs_dir.is_absolute():
        runs_dir = root / runs_dir
    run_dir = runs_dir / run_id
    if not (run_dir / "manifest.json").is_file():
        return None, {"status": "failed", "error": f"run not found: {run_id}"}, f"run not found: {run_id}"
    manifest = core.read_manifest(run_dir)
    task_id = manifest.get("task_id")
    backend = backend or manifest.get("backend") or "hermes"
    max_turns = max_turns if max_turns is not None else manifest.get("max_turns")
    return run_one(task_id, root, config, max_turns=max_turns, backend=backend)
