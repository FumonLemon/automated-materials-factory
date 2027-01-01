import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import orchestrator as core  # noqa: E402
from taskpack import TaskPack, leak_check, validate_task  # noqa: E402


def make_task(root: Path, marker="SECRET_MARKER_XYZ"):
    task = root / "tasks" / "demo"
    for stage in (1, 2, 3):
        (task / "stages" / str(stage) / "public" / "data").mkdir(parents=True)
        (task / "stages" / str(stage) / "goal.md").write_text(f"# goal {stage}\n", encoding="utf-8")
        (task / "stages" / str(stage) / "public" / "data" / f"stage{stage}.csv").write_text(
            f"stage,value\n{stage},1\n", encoding="utf-8"
        )
    (task / "private").mkdir()
    (task / "private" / "reference.md").write_text(f"reference answer {marker}\n", encoding="utf-8")
    (task / "acceptance.md").write_text("- report exists\n", encoding="utf-8")
    (task / "provenance.md").write_text("synthetic\n", encoding="utf-8")
    (task / "task.md").write_text("demo task\n", encoding="utf-8")
    (task / "task.json").write_text(json.dumps({"leak_markers": [marker]}), encoding="utf-8")
    return task


class TestTaskPack(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.task = make_task(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_validate_task_ok_and_missing(self):
        self.assertEqual(validate_task(self.task), [])
        (self.task / "acceptance.md").unlink()
        errors = validate_task(self.task)
        self.assertTrue(any("acceptance.md" in e for e in errors))

    def test_validate_task_missing_provenance_and_private(self):
        (self.task / "provenance.md").unlink()
        (self.task / "private" / "reference.md").unlink()
        errors = validate_task(self.task)
        self.assertTrue(any("provenance.md" in e for e in errors))
        self.assertTrue(any("private/reference.md" in e for e in errors))

    def test_copy_public_cumulative_and_private_isolation(self):
        ws = self.root / "ws"
        t = TaskPack(self.task)
        t.copy_public(1, ws)
        self.assertTrue((ws / "data" / "stage1.csv").is_file())
        self.assertFalse((ws / "data" / "stage2.csv").exists())
        t.copy_public(2, ws)
        self.assertTrue((ws / "data" / "stage1.csv").is_file())
        self.assertTrue((ws / "data" / "stage2.csv").is_file())
        self.assertFalse((ws / "private").exists())
        self.assertFalse(any("reference" in p.name or "acceptance" in p.name for p in ws.rglob("*")))
        self.assertNotIn("SECRET_MARKER_XYZ", "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in ws.rglob("*") if p.is_file()))

    def test_scientist_view_readonly(self):
        t = TaskPack(self.task)
        view = self.root / "view"
        prompt = self.root / "scientist_prompt.md"
        prompt.write_text("prompt", encoding="utf-8")
        files = t.build_scientist_view(2, view, prompt)
        self.assertIn("AGENTS.md", files)
        self.assertTrue((view / "data" / "stage2.csv").is_file())
        with self.assertRaises(OSError):
            (view / "should_not_exist.txt").write_text("x", encoding="utf-8")
        # rebuilding works despite read-only dirs
        files = t.build_scientist_view(3, view, prompt)
        self.assertIn("data/stage3.csv", files)

    def test_leak_check_marker_and_filename(self):
        ws = self.root / "ws2"
        ws.mkdir()
        (ws / "report.md").write_text("clean", encoding="utf-8")
        self.assertEqual(leak_check(ws, self.task), [])
        (ws / "notes.md").write_text("has SECRET_MARKER_XYZ inside", encoding="utf-8")
        leaks = leak_check(ws, self.task)
        self.assertTrue(any("SECRET_MARKER_XYZ" in x for x in leaks))
        (ws / "reference.md").write_text("x", encoding="utf-8")
        leaks = leak_check(ws, self.task)
        self.assertTrue(any("reference.md" in x for x in leaks))


class TestOrchestratorWithTask(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.task_dir = make_task(self.root)
        self.config = {
            "models": {"scientist": {"provider": "p", "model": "m1"}, "researcher": {"provider": "p", "model": "m2"}},
            "max_turns": 10,
            "runs_dir": str(self.root / "runs"),
            "stages": 3,
        }

    def tearDown(self):
        self.tmp.cleanup()

    def test_context_stage_copy_and_isolation(self):
        run_dir, _ = core.create_run("demo", self.config, root=self.root)
        seen_scientist = []
        seen_researcher = []

        class Sci:
            def __init__(self):
                self.i = 0
                self.steps = [
                    {"action": "ASK", "intent": "追问", "message": "请分析阶段一数据并写报告。"},
                    {"action": "ASK", "intent": "验证", "message": "请检查报告里的数字并由公开数据复算。"},
                    {"action": "ADVANCE", "intent": "推进", "message": "进入阶段二。"},
                    {"action": "STOP", "intent": "停止", "message": ""},
                ]

            def __call__(self, ctx):
                seen_scientist.append(dict(ctx))
                step = self.steps[min(self.i, len(self.steps) - 1)]
                self.i += 1
                return dict(step)

        class Res:
            def __call__(self, ctx):
                seen_researcher.append(dict(ctx))
                ws = Path(ctx["workspace"])
                (ws / "submission").mkdir(exist_ok=True)
                (ws / "submission" / "report.md").write_text("ok", encoding="utf-8")
                return {"reply": "已写报告。", "session_id": "sess"}

        task = TaskPack(self.task_dir)
        manifest = core.Orchestrator(run_dir, Sci(), Res(), max_turns=10, stages=3, task=task).run()
        self.assertEqual(manifest["status"], "done")
        self.assertEqual(manifest["stage"], 2)
        ws = run_dir / "workspace"
        self.assertTrue((ws / "data" / "stage1.csv").is_file())
        self.assertTrue((ws / "data" / "stage2.csv").is_file())
        self.assertFalse((ws / "data" / "stage3.csv").exists())
        self.assertTrue(seen_scientist[0]["stage_goal"].startswith("# goal 1"))
        self.assertIn("reference answer", seen_scientist[0]["reference"])
        self.assertIn("public_files", seen_scientist[0])
        self.assertNotIn("reference", seen_researcher[0])
        self.assertNotIn("SECRET_MARKER_XYZ", "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in ws.rglob("*") if p.is_file()))

    def test_scientist_retry_once_then_ok(self):
        run_dir, _ = core.create_run("demo", self.config, root=self.root)
        ctxs = []

        class Sci:
            def __init__(self):
                self.calls = 0

            def __call__(self, ctx):
                self.calls += 1
                ctxs.append(dict(ctx))
                if self.calls == 1:
                    return {"action": "ASK", "intent": "追问", "message": "继续"}
                if self.calls == 2:
                    return {"action": "ASK", "intent": "追问", "message": "请读取 data/stage1.csv 并写出报告。"}
                return {"action": "STOP", "intent": "停止", "message": ""}

        manifest = core.Orchestrator(run_dir, Sci(), core.FakeResearcher(), max_turns=3).run()
        self.assertEqual(manifest["status"], "done")
        self.assertEqual(manifest["turns"], 1)
        self.assertEqual(len(ctxs), 3)
        self.assertTrue(ctxs[1]["retry_reason"])

    def test_scientist_invalid_twice_fails(self):
        run_dir, _ = core.create_run("demo", self.config, root=self.root)
        class Bad:
            def __call__(self, ctx):
                return {"action": "ASK", "intent": "追问", "message": ""}
        with self.assertRaises(core.ScientistProtocolError):
            core.Orchestrator(run_dir, Bad(), core.FakeResearcher(), max_turns=3).run()
        manifest = core.read_manifest(run_dir)
        self.assertEqual(manifest["status"], "failed")

    def test_scientist_reference_marker_is_retried(self):
        run_dir, _ = core.create_run("demo", self.config, root=self.root)
        seen = []

        class Sci:
            def __init__(self):
                self.calls = 0

            def __call__(self, ctx):
                self.calls += 1
                seen.append(dict(ctx))
                if self.calls == 1:
                    return {"action": "ASK", "intent": "追问", "message": "答案是 SECRET_MARKER_XYZ"}
                if self.calls == 2:
                    return {"action": "ASK", "intent": "追问", "message": "请读取 data/stage1.csv 并写报告。"}
                return {"action": "STOP", "intent": "停止", "message": ""}

        task = TaskPack(self.task_dir)
        core.Orchestrator(run_dir, Sci(), core.FakeResearcher(), max_turns=3, task=task).run()
        self.assertIn("private reference marker", seen[1]["retry_reason"])


if __name__ == "__main__":
    unittest.main()
