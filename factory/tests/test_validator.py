import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from report import build_report  # noqa: E402
from validator import validate_run, validate_workspace  # noqa: E402


def make_fixture(root: Path):
    task = root / "tasks" / "demo"
    (task / "private").mkdir(parents=True)
    (task / "task.json").write_text(json.dumps({"leak_markers": ["LEAK_MARK"]}), encoding="utf-8")
    (task / "private" / "reference.md").write_text("ref LEAK_MARK", encoding="utf-8")
    run = root / "runs" / "r1"
    ws = run / "workspace"
    (ws / "submission").mkdir(parents=True)
    (ws / "evidence").mkdir()
    (ws / "submission" / "report.md").write_text("# report\n硬度随温度变化。\n", encoding="utf-8")
    (ws / "evidence" / "summary.csv").write_text("t,mean\n180,120\n", encoding="utf-8")
    (ws / "analysis.py").write_text("print('ok')\n", encoding="utf-8")
    (ws / "data").mkdir()
    (ws / "data" / "a.csv").write_text("t,h\n180,120\n", encoding="utf-8")
    sid = "sess-good"
    manifest = {
        "run_id": "r1", "task_id": "demo", "status": "done", "stage": 3, "turns": 1,
        "researcher_session_id": sid, "scientist_session_id": "sci",
        "models": {}, "created_at": "t0", "updated_at": "t1", "files": [], "validation": None, "receipt": None,
        "backend": "hermes", "stop_reason": "stop", "error": None,
    }
    (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    db = root / "state.db"
    conn = sqlite3.connect(str(db))
    conn.execute("create table messages (id integer primary key, session_id text, role text, content text)")
    conn.executemany(
        "insert into messages (session_id, role, content) values (?,?,?)",
        [
            (sid, "user", "请分析 data/a.csv 中硬度随温度的变化，并写出报告。"),
            (sid, "assistant", "已完成分析并写入 submission/report.md。"),
        ],
    )
    conn.commit()
    conn.close()
    return run, task, db


class TestValidator(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.run, self.task, self.db = make_fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_good_fixture_passes(self):
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        self.assertTrue(res["passed"], res["checks"])
        self.assertTrue((self.run / "validation.json").is_file())

    def test_missing_evidence_fails(self):
        (self.run / "workspace" / "evidence" / "summary.csv").unlink()
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        self.assertFalse(res["passed"])
        failed = {c["name"] for c in res["checks"] if not c["passed"]}
        self.assertIn("deliverable_evidence", failed)

    def test_alternative_report_and_json_evidence_pass(self):
        ws = self.run / "workspace"
        (ws / "submission" / "report.md").rename(ws / "submission" / "stage1_report.md")
        (ws / "evidence" / "summary.csv").unlink()
        (ws / "evidence" / "summary.json").write_text('{"mean": 120}\n', encoding="utf-8")
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        self.assertTrue(res["passed"], res["checks"])

    def test_dependency_dir_ignored_by_sensitive_and_leak_scan(self):
        venv = self.run / "workspace" / ".venv" / "lib" / "site-packages" / "pytz"
        venv.mkdir(parents=True)
        (venv / "reference.py").write_text("contact: person@example.com token=abcdefgh12345678 LEAK_MARK\n", encoding="utf-8")
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        self.assertTrue(res["passed"], res["checks"])

    def test_secret_and_leak_fail(self):
        report = self.run / "workspace" / "submission" / "report.md"
        report.write_text("contact me at person@example.com，答案 LEAK_MARK\n", encoding="utf-8")
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        failed = {c["name"] for c in res["checks"] if not c["passed"]}
        self.assertIn("sensitive_scan", failed)
        self.assertIn("answer_leak", failed)

    def test_decimal_number_not_phone(self):
        (self.run / "workspace" / "data" / "a.csv").write_text(
            "x,y\n1,1.18265993266\n2,65.9680948945988\n", encoding="utf-8"
        )
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        self.assertTrue(res["passed"], res["checks"])

    def test_stage_incomplete_fails(self):
        m = json.loads((self.run / "manifest.json").read_text(encoding="utf-8"))
        m["stage"] = 1
        (self.run / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        failed = {c["name"] for c in res["checks"] if not c["passed"]}
        self.assertIn("stage_complete", failed)

    def test_banned_user_message_fails(self):
        conn = sqlite3.connect(str(self.db))
        conn.execute("update messages set content='继续' where role='user'")
        conn.commit()
        conn.close()
        res = validate_run(self.run, task_dir=self.task, db_path=self.db)
        failed = {c["name"] for c in res["checks"] if not c["passed"]}
        self.assertIn("user_inputs_not_empty_or_banned", failed)

    def test_report_generation_syncs(self):
        raw, sync = build_report(self.run, self.root / "vault", root=self.root, db_path=self.db)
        self.assertTrue(raw.is_file())
        self.assertTrue(sync.is_file())
        self.assertEqual(sync, self.root / "vault" / "运行记录" / "r1" / "运行报告.md")
        self.assertIn("运行报告", sync.read_text(encoding="utf-8"))

    def test_external_workspace_validation(self):
        ws = self.root / "manual"
        (ws / "submission").mkdir(parents=True)
        (ws / "evidence").mkdir()
        (ws / "submission" / "report.md").write_text("# report\n", encoding="utf-8")
        (ws / "evidence" / "e.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (ws / "analysis.py").write_text("print(1)\n", encoding="utf-8")
        res = validate_workspace(ws)
        self.assertTrue(res["passed"], res["checks"])
        (ws / "submission" / "report.md").unlink()
        res = validate_workspace(ws)
        self.assertFalse(res["passed"])
        self.assertIn("deliverable_report", {c["name"] for c in res["checks"] if not c["passed"]})


if __name__ == "__main__":
    unittest.main()
