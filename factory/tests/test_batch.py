import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import orchestrator as core  # noqa: E402
from batch import batch_run, retry_run  # noqa: E402


class TestBatch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "tasks" / "_smoke").mkdir(parents=True)
        (self.root / "tasks" / "_smoke" / "task.md").write_text("# smoke\n", encoding="utf-8")
        (self.root / "runs").mkdir()
        self.config = {
            "models": {"scientist": {"provider": "p", "model": "m1"}, "researcher": {"provider": "p", "model": "m2"}},
            "max_turns": 10,
            "runs_dir": "runs",
            "stages": 3,
        }

    def tearDown(self):
        self.tmp.cleanup()

    def test_parallel_two_smoke_isolated(self):
        batch_dir, batch, _ = batch_run(["_smoke", "_smoke"], self.root, self.config, workers=2, max_turns=2, backend="fake", sync=False)
        stats = batch["stats"]
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["done"], 2)
        run_ids = [e["run_id"] for e in batch["runs"]]
        self.assertEqual(len(set(run_ids)), 2)
        workspaces = [Path(e["run_dir"]) / "workspace" for e in batch["runs"]]
        self.assertNotEqual(workspaces[0], workspaces[1])
        self.assertTrue((batch_dir / "batch.json").is_file())
        self.assertTrue((batch_dir / "batch_report.md").is_file())
        saved = json.loads((batch_dir / "batch.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["stats"]["done"], 2)

    def test_failure_does_not_block_others(self):
        batch_dir, batch, _ = batch_run(["_smoke", "missing_task"], self.root, self.config, workers=2, max_turns=2, backend="fake", sync=False)
        stats = batch["stats"]
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["done"], 1)
        self.assertEqual(stats["failed"], 1)
        self.assertEqual(len(stats["failure_reasons"]), 1)
        self.assertIn("missing_task", stats["failure_reasons"][0]["error"])

    def test_retry_creates_new_run(self):
        run_dir, manifest = core.create_run("_smoke", self.config, root=self.root, backend="fake", max_turns=2)
        manifest["status"] = "failed"
        manifest["error"] = "simulated failure"
        core.save_manifest(run_dir, manifest)
        new_dir, new_manifest, error = retry_run(manifest["run_id"], self.root, self.config, backend="fake")
        self.assertIsNone(error)
        self.assertNotEqual(new_manifest["run_id"], manifest["run_id"])
        self.assertNotEqual(new_dir, run_dir)
        self.assertEqual(new_manifest["task_id"], "_smoke")


if __name__ == "__main__":
    unittest.main()
