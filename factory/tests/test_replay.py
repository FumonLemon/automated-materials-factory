import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from replay import build_replay  # noqa: E402


class TestReplay(unittest.TestCase):
    def test_build_replay_from_session_db(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        run = root / "run"
        (run / "logs").mkdir(parents=True)
        (run / "workspace" / "submission").mkdir(parents=True)
        (run / "workspace" / "submission" / "report.md").write_text("# final report\n", encoding="utf-8")
        sid = "sess-1"
        manifest = {
            "run_id": "r1",
            "task_id": "demo",
            "status": "done",
            "turns": 1,
            "stage": 1,
            "stop_reason": "stop",
            "researcher_session_id": sid,
            "scientist_session_id": "sci",
            "files": ["submission/report.md"],
        }
        (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        transcript = [
            {"event": "turn", "turn": 1, "stage": 1, "user_message": "请分析数据并写报告。", "files_changed": ["submission/report.md"]},
            {"event": "stop", "message": "完成"},
        ]
        (run / "logs" / "transcript.jsonl").write_text(
            "\n".join(json.dumps(x, ensure_ascii=False) for x in transcript), encoding="utf-8"
        )
        db = root / "state.db"
        conn = sqlite3.connect(str(db))
        conn.execute(
            "create table messages (id integer primary key, session_id text, role text, content text, "
            "tool_calls text, tool_name text, tool_call_id text)"
        )
        calls = json.dumps([{"id": "c1", "type": "function", "function": {"name": "terminal", "arguments": '{"command": "ls"}'}}])
        conn.executemany(
            "insert into messages (session_id, role, content, tool_calls, tool_name, tool_call_id) values (?,?,?,?,?,?)",
            [
                (sid, "user", "请分析数据并写报告。", None, None, None),
                (sid, "assistant", "我先看看目录。", calls, None, None),
                (sid, "tool", '{"output": "data.csv"}', None, "terminal", "c1"),
                (sid, "assistant", "已生成 report.md。", None, None, None),
            ],
        )
        conn.commit()
        conn.close()

        out = build_replay(run, root / "out", db_path=db)
        text = out.read_text(encoding="utf-8")
        self.assertIn("请分析数据并写报告。", text)
        self.assertIn("terminal", text)
        self.assertIn("已生成 report.md。", text)
        self.assertIn("[最终报告](最终报告.md)", text)
        self.assertEqual(out, root / "out" / "r1" / "对话回放.md")
        self.assertTrue((root / "out" / "r1" / "最终报告.md").is_file())


if __name__ == "__main__":
    unittest.main()
