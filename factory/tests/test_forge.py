import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import forge_runner as fr  # noqa: E402


class TestForgeRunner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copy2(ROOT / "forge_rubric.json", self.root / "forge_rubric.json")
        shutil.copy2(ROOT / "config.json", self.root / "config.json")
        shutil.copytree(ROOT / "prompts", self.root / "prompts")
        sdir = self.root / "forge" / "src1" / "source_data"
        sdir.mkdir(parents=True)
        (sdir / "data.csv").write_text("x,y\n1,2\n", encoding="utf-8")
        (self.root / "forge" / "src1" / "source_card.md").write_text("# card\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_resume_and_manifest(self):
        sdir, m1 = fr.init_source("src1", self.root)
        self.assertEqual(m1["source_id"], "src1")
        self.assertEqual(m1["status"], "initialized")
        self.assertTrue((sdir / "forge_manifest.json").is_file())
        m1["status"] = "analyst_done"
        fr.save_manifest("src1", m1, self.root)
        _, m2 = fr.init_source("src1", self.root)
        self.assertEqual(m2["status"], "analyst_done")
        self.assertEqual(m2["created_at"], m1["created_at"])

    def test_run_analyst_fake_runner_success(self):
        def fake(role, query, sdir):
            self.assertIn("## 当前数据源文件", query)
            (sdir / "evidence_ledger.md").write_text("# ledger\n42 rows\n", encoding="utf-8")
            (sdir / "evidence" / "analyze.py").write_text("print(1)\n", encoding="utf-8")
            return "summary\n", "session_id: fake-sid\n"
        meta = fr.run_role("src1", "analyst", root=self.root, runner_fn=fake)
        self.assertEqual(meta["status"], "complete")
        self.assertEqual(meta["session_id"], "fake-sid")
        m = fr.load_manifest("src1", self.root)
        self.assertEqual(m["status"], "analyst_done")
        self.assertEqual(m["roles"]["analyst"]["session_id"], "fake-sid")

    def test_run_role_missing_artifacts_fails_closed(self):
        def fake(role, query, sdir):
            return "did nothing", "session_id: fake-sid\n"
        with self.assertRaises(RuntimeError):
            fr.run_role("src1", "analyst", root=self.root, runner_fn=fake)
        m = fr.load_manifest("src1", self.root)
        self.assertEqual(m["status"], "failed")
        self.assertEqual(m["roles"]["analyst"]["status"], "failed")
        self.assertIn("missing", m["error"])

    def test_empty_source_data_rejected(self):
        sdir = self.root / "forge" / "empty" / "source_data"
        sdir.mkdir(parents=True)
        with self.assertRaises(ValueError):
            fr.run_role("empty", "analyst", root=self.root)

    def test_solver_requires_task_candidate(self):
        with self.assertRaises(ValueError):
            fr.run_solver("src1", root=self.root)
        with self.assertRaises(ValueError):
            fr.run_role("src1", "solver", root=self.root)


if __name__ == "__main__":
    unittest.main()
