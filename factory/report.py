"""Generate a human-readable run report and sync it into the Obsidian vault."""
from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path

from validator import validate_run


def build_report(run_dir, obsidian_dir, root=None, db_path=None) -> tuple:
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    validation = validate_run(run_dir, root=root, db_path=db_path)
    transcript = []
    tpath = run_dir / "logs" / "transcript.jsonl"
    if tpath.exists():
        transcript = [json.loads(x) for x in tpath.read_text(encoding="utf-8").splitlines() if x.strip()]
    turn_events = [e for e in transcript if e.get("event") == "turn"]
    advances = [e for e in transcript if e.get("event") == "advance"]
    files = manifest.get("files") or []
    failed = [c for c in validation["checks"] if not c["passed"]]

    lines = [
        f"# 运行报告：{manifest.get('run_id')}",
        "",
        f"- 任务：`{manifest.get('task_id')}` · 后端：`{manifest.get('backend')}`",
        f"- 状态：`{manifest.get('status')}` · 轮次：{manifest.get('turns')} · 阶段：{manifest.get('stage')} · 停止原因：`{manifest.get('stop_reason')}`",
        f"- 校验：{'PASS' if validation['passed'] else 'FAIL'}" + (f"（失败项：{', '.join(c['name'] for c in failed)}）" if failed else ""),
        f"- researcher session：`{manifest.get('researcher_session_id')}`",
        f"- scientist session：`{manifest.get('scientist_session_id')}`",
        f"- 创建/更新：{manifest.get('created_at')} → {manifest.get('updated_at')}",
        "",
        "## 阶段与轮次",
        "",
    ]
    for e in transcript:
        if e.get("event") == "turn":
            lines.append(f"- 轮次 {e.get('turn')}（阶段 {e.get('stage')}，意图 {e.get('intent')}）：文件变化 {', '.join(e.get('files_changed') or []) or '无'}")
        elif e.get("event") == "advance":
            lines.append(f"- 进入阶段 {e.get('stage')}：{(e.get('message') or '')[:120]}")
        elif e.get("event") == "stop":
            lines.append(f"- 结束：{(e.get('message') or '')[:160]}")

    lines += ["", "## 工作区产物", ""]
    for f in files:
        lines.append(f"- `{f}`")

    lines += ["", "## 校验明细", ""]
    for c in validation["checks"]:
        lines.append(f"- {'PASS' if c['passed'] else 'FAIL'} `{c['name']}` {c.get('detail', '')}".rstrip())

    if failed:
        lines += ["", "## 问题", ""]
        for c in failed:
            lines.append(f"- `{c['name']}`：{c.get('detail', '')}")

    replay = Path(obsidian_dir) / "运行记录" / str(manifest.get("run_id")) / "对话回放.md"
    if replay.exists():
        lines += ["", f"## 对话回放", "", f"[[汇报/运行记录/{manifest.get('run_id')}/对话回放|对话回放]]"]

    text = "\n".join(lines).rstrip() + "\n"
    raw_dir = Path(root) / "reports" if root else run_dir.parent.parent / "reports"
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path = raw_dir / f"{manifest.get('run_id')}.md"
    raw_path.write_text(text, encoding="utf-8")

    obsidian_dir = Path(obsidian_dir)
    run_out = obsidian_dir / "运行记录" / str(manifest.get("run_id"))
    run_out.mkdir(parents=True, exist_ok=True)
    sync_path = run_out / "运行报告.md"
    sync_path.write_text(text, encoding="utf-8")
    return raw_path, sync_path
