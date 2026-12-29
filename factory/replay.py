"""Render a run's session as an Obsidian-friendly Markdown replay."""
from __future__ import annotations

import json
import os
import shutil
import sqlite3
from pathlib import Path


def _default_db():
    home = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
    return home / "state.db"


def load_session_messages(session_id, db_path=None):
    db_path = Path(db_path) if db_path else _default_db()
    if not session_id or not db_path.exists():
        return []
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "select id, role, content, tool_calls, tool_name, tool_call_id from messages "
            "where session_id=? order by id",
            (session_id,),
        ).fetchall()
    finally:
        conn.close()
    return [dict(r) for r in rows]


def _short(text, limit=220):
    text = " ".join(str(text or "").split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _summarize_args(name, raw_args):
    try:
        args = json.loads(raw_args or "{}")
    except (TypeError, json.JSONDecodeError):
        return _short(raw_args, 160)
    if name == "terminal":
        return "`" + _short(args.get("command", ""), 200) + "`"
    for key in ("path", "file_path", "target", "query", "pattern"):
        if args.get(key):
            return "`" + _short(args[key], 160) + "`"
    return _short(json.dumps(args, ensure_ascii=False), 160)


def _short_result(content, limit=180):
    if content is None:
        return ""
    try:
        obj = json.loads(content)
        if isinstance(obj, dict):
            for key in ("output", "content", "diff", "error", "message"):
                if obj.get(key):
                    return _short(obj[key], limit)
            return _short(json.dumps(obj, ensure_ascii=False), limit)
    except (TypeError, json.JSONDecodeError):
        pass
    return _short(content, limit)


def _session_turns(rows):
    turns = []
    current = None
    for row in rows:
        if row["role"] == "user":
            if current is not None:
                turns.append(current)
            current = {"user": row.get("content") or "", "messages": []}
        elif current is not None:
            current["messages"].append(row)
    if current is not None:
        turns.append(current)
    return turns


def _turn_entries(messages):
    entries = []
    call_index = {}
    for msg in messages:
        role = msg.get("role")
        if role == "assistant":
            content = (msg.get("content") or "").strip()
            if content:
                entries.append({"kind": "assistant", "text": content})
            if msg.get("tool_calls"):
                try:
                    calls = json.loads(msg["tool_calls"])
                except json.JSONDecodeError:
                    calls = []
                for call in calls:
                    fn = call.get("function") or {}
                    cid = call.get("id") or call.get("call_id")
                    entry = {
                        "kind": "tool",
                        "name": fn.get("name", "tool"),
                        "args": _summarize_args(fn.get("name", ""), fn.get("arguments")),
                        "result": "",
                    }
                    entries.append(entry)
                    if cid:
                        call_index[cid] = entry
        elif role == "tool":
            entry = call_index.get(msg.get("tool_call_id"))
            if entry is not None:
                entry["result"] = _short_result(msg.get("content"))
    return entries


def build_replay(run_dir, out_dir, db_path=None) -> Path:
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    transcript = []
    tpath = run_dir / "logs" / "transcript.jsonl"
    if tpath.exists():
        transcript = [json.loads(line) for line in tpath.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = load_session_messages(manifest.get("researcher_session_id"), db_path=db_path)
    turns = _session_turns(rows)
    transcript_turns = [r for r in transcript if r.get("event") == "turn"]

    lines = [
        f"# 对话回放：{manifest.get('run_id')}",
        "",
        f"- 任务：`{manifest.get('task_id')}`",
        f"- 状态：`{manifest.get('status')}` · 轮次：{manifest.get('turns')} · 最终阶段：{manifest.get('stage')}",
        f"- 结束原因：`{manifest.get('stop_reason')}`",
        f"- researcher session：`{manifest.get('researcher_session_id')}`",
        f"- scientist session：`{manifest.get('scientist_session_id')}`",
        f"- 工作区：`{run_dir / 'workspace'}`",
        "",
        "> 说明：下面按轮次展示模拟科学家（用户）与科研 Agent 的交互；工具调用和结果做了单行摘要，完整原始记录在 `logs/transcript.jsonl` 与 `~/.hermes/state.db`。",
        "",
    ]

    report_src = run_dir / "workspace" / "submission" / "report.md"
    if report_src.is_file():
        out_dir = Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        report_name = f"{manifest.get('run_id')}-report"
        shutil.copy2(report_src, out_dir / f"{report_name}.md")
        lines.insert(8, f"- 最终报告：[[{report_name}]]")
        lines.insert(9, "")

    turn_no = 0
    for event in transcript:
        etype = event.get("event")
        if etype == "turn":
            if turn_no >= len(turns):
                break
            turn = turns[turn_no]
            turn_no += 1
            stage = event.get("stage", manifest.get("stage"))
            lines.append(f"## 轮次 {turn_no} · 阶段 {stage}")
            lines.append("")
            lines.append("### 模拟科学家（user）")
            lines.append("")
            lines.append("> " + (turn["user"] or "").replace("\n", "\n> "))
            lines.append("")
            entries = _turn_entries(turn["messages"])
            if entries:
                lines.append("### 科研 Agent 与工具")
                lines.append("")
                for entry in entries:
                    if entry["kind"] == "assistant":
                        lines.append("")
                        lines.append(entry["text"])
                        lines.append("")
                    else:
                        lines.append(f"- 🔧 `{entry['name']}` {entry['args']}")
                        if entry["result"]:
                            lines.append(f"  - 结果：{entry['result']}")
                lines.append("")
            changed = event.get("files_changed") or []
            if changed:
                lines.append("**本轮文件变化**：" + "、".join(f"`{x}`" for x in changed))
                lines.append("")
        elif etype == "advance":
            msg = event.get("message") or "进入下一阶段"
            lines.append(f"> 🔭 **阶段推进**（阶段 {event.get('stage')}）：{msg}")
            lines.append("")
        elif etype == "stop":
            msg = event.get("message") or "结束"
            lines.append(f"> ✅ **结束**：{msg}")
            lines.append("")

    files = manifest.get("files") or []
    lines.append("## 最终工作区文件")
    lines.append("")
    for f in files:
        lines.append(f"- `{f}`")
    lines.append("")
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{manifest.get('run_id')}.md"
    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return out_path
