import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "bin" / "factory"


class TestCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "tasks" / "_smoke").mkdir(parents=True)
        (self.root / "tasks" / "_smoke" / "task.md").write_text("# smoke\n", encoding="utf-8")
        (self.root / "runs").mkdir()
        (self.root / "config.json").write_text(
            '{"models":{"scientist":{"provider":"p","model":"m1"},"researcher":{"provider":"p","model":"m2"}},'
            '"max_turns":40,"runs_dir":"runs","stages":3}',
            encoding="utf-8",
        )
        self.env = dict(os.environ, FACTORY_ROOT=str(self.root))

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return subprocess.run([str(BIN), *args], env=self.env, capture_output=True, text=True, timeout=30)

    def test_config_prints_both_models(self):
        res = self.run_cli("config")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn('"scientist"', res.stdout)
        self.assertIn('"researcher"', res.stdout)

    def test_run_fake_list_and_validate(self):
        res = self.run_cli("run", "_smoke", "--max-turns", "3", "--backend", "fake")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("status: done", res.stdout)
        runs = list((self.root / "runs").iterdir())
        self.assertEqual(len(runs), 1)
        run_id = runs[0].name
        res = self.run_cli("list")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn(run_id, res.stdout)
        res = self.run_cli("validate", run_id)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("PASS  manifest_fields", res.stdout)

    def test_unknown_task_fails(self):
        res = self.run_cli("run", "no_such_task")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("task not found", res.stderr)

    def test_hermes_backend_requires_valid_task_pack(self):
        res = self.run_cli("run", "_smoke", "--backend", "hermes")
        self.assertEqual(res.returncode, 1)
        self.assertIn("invalid task pack", res.stderr)

    def test_validate_task_smoke_in_temp_root(self):
        res = self.run_cli("validate-task", "_smoke")
        self.assertEqual(res.returncode, 1)  # temp root only has task.md


if __name__ == "__main__":
    unittest.main()
