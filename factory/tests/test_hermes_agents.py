import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import hermes_agents as ha  # noqa: E402


class TestHermesAgents(unittest.TestCase):
    def test_model_args(self):
        self.assertEqual(
            ha._model_args({"provider": "deepseek", "model": "deepseek-flash"}),
            ["--provider", "deepseek", "-m", "deepseek-flash"],
        )

    def test_split_session_from_stderr(self):
        sid, reply = ha._split_session("final answer\n", "\nsession_id: local-abc123\n")
        self.assertEqual(sid, "local-abc123")
        self.assertEqual(reply, "final answer")

    def test_researcher_nonzero_exit_records_stderr(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        ws = Path(tmp.name) / "workspace"
        ws.mkdir()
        researcher = ha.HermesResearcher(ws, {"provider": "p", "model": "m"}, timeout=5)
        fake = subprocess.CompletedProcess(args=[], returncode=1, stdout="", stderr="boom failure snippet")
        with mock.patch.object(ha.subprocess, "run", return_value=fake):
            with self.assertRaises(RuntimeError) as ctx:
                researcher({"message": "hi"})
        self.assertIn("hermes exited 1", str(ctx.exception))
        self.assertIn("boom failure snippet", str(ctx.exception))

    def test_researcher_timeout(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        ws = Path(tmp.name) / "workspace"
        ws.mkdir()
        researcher = ha.HermesResearcher(ws, {"provider": "p", "model": "m"}, timeout=1)
        with mock.patch.object(ha.subprocess, "run", side_effect=subprocess.TimeoutExpired("hermes", 1)):
            with self.assertRaises(RuntimeError) as ctx:
                researcher({"message": "hi"})
        self.assertIn("timed out", str(ctx.exception))

    def test_scientist_invalid_action_returns_invalid(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        view = root / "view"
        view.mkdir()
        scientist = ha.HermesScientist(view, {"provider": "p", "model": "m"}, timeout=5)
        fake = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout='{"action":"BOGUS","message":"x"}\n',
            stderr="session_id: local-sci\n",
        )
        with mock.patch.object(ha.subprocess, "run", return_value=fake):
            action = scientist({"stage": 1, "stages": 3, "turn": 0, "max_turns": 5})
        self.assertEqual(action["action"], "INVALID")
        self.assertEqual(action["session_id"], "local-sci")

    def test_scientist_message_contains_context(self):
        msg = ha.build_scientist_message(
            {
                "stage": 1,
                "stages": 3,
                "turn": 0,
                "max_turns": 5,
                "stage_goal": "goal text",
                "acceptance": "accept text",
                "reference": "ref text",
                "public_files": ["data/a.csv"],
                "last_reply": None,
                "files_changed": [],
            }
        )
        for token in ("goal text", "accept text", "ref text", "data/a.csv", "JSON"):
            self.assertIn(token, msg)
        self.assertIn("第 1 轮消息", msg)
        self.assertIn("不要一次性列出全部验收细则", msg)
        msg2 = ha.build_scientist_message(
            {
                "stage": 1,
                "stages": 3,
                "turn": 1,
                "stage_turns": 1,
                "min_stage_turns": 2,
                "max_turns": 5,
                "stage_goal": "goal text",
                "acceptance": "accept text",
                "reference": "ref text",
                "public_files": ["data/a.csv"],
                "last_reply": "上一轮结果",
                "files_changed": ["evidence/a.csv"],
            }
        )
        self.assertIn("这是当前阶段的第 2 轮", msg2)
        self.assertIn("引用上一轮的具体数值", msg2)
        self.assertIn("硬上限 1200 字", msg2)
        self.assertIn("人类顶尖科学家", msg2)


if __name__ == "__main__":
    unittest.main()
