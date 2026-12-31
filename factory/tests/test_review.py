import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import review  # noqa: E402


def role_payload(role, score=3.0, blocker=False):
    rubric = review.load_rubric()
    scores = [
        {"id": c["id"], "score": score, "reason": "理由", "evidence": ["task.md"]}
        for c in rubric["roles"][role]["criteria"]
    ]
    issues = []
    if blocker:
        issues = [{"severity": "blocker", "issue": "参考答案不可复现", "evidence": "data/x.csv", "suggested_fix": "重算"}]
    return {
        "role": role,
        "scores": scores,
        "critical_issues": issues,
        "verdict": "pass" if not blocker else "revise",
        "summary": "summary",
    }


def write_minimal_task(task_dir, *, not_for_upload=False, placeholder=False, license_ok=True):
    task_dir = Path(task_dir)
    (task_dir / "private").mkdir(parents=True, exist_ok=True)
    (task_dir / "task.md").write_text("# 测试题\n", encoding="utf-8")
    (task_dir / "acceptance.md").write_text("PLACEHOLDER\n" if placeholder else "验收条件\n", encoding="utf-8")
    (task_dir / "provenance.md").write_text("许可待核对\n" if not license_ok else "许可：CC-BY-4.0\n", encoding="utf-8")
    (task_dir / "private" / "reference.md").write_text("PLACEHOLDER\n" if placeholder else "参考结论\n", encoding="utf-8")
    for stage in (1, 2, 3):
        pub = task_dir / "stages" / str(stage) / "public" / "data"
        pub.mkdir(parents=True, exist_ok=True)
        (task_dir / "stages" / str(stage) / "goal.md").write_text("PLACEHOLDER\n" if placeholder else "目标\n", encoding="utf-8")
        (pub / "x.csv").write_text("x\n", encoding="utf-8")
    (task_dir / "task.json").write_text(json.dumps({
        "task_id": task_dir.name,
        "leak_markers": [],
        "not_for_upload": not_for_upload,
    }, ensure_ascii=False), encoding="utf-8")


class TestReviewPure(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.rubric = review.load_rubric()

    def tearDown(self):
        self.tmp.cleanup()

    def test_rubric_loads_and_weights_sum_100(self):
        self.assertEqual(review.validate_rubric(self.rubric), [])
        for role in review.ROLES:
            total = sum(c["weight"] for c in self.rubric["roles"][role]["criteria"])
            self.assertEqual(total, 100)

    def test_bad_rubric_weight_sum(self):
        bad = json.loads(json.dumps(self.rubric))
        bad["roles"]["domain_expert"]["criteria"][0]["weight"] = 99
        errors = review.validate_rubric(bad)
        self.assertTrue(any("weights sum" in e for e in errors))

    def test_decision_thresholds(self):
        th = self.rubric["thresholds"]
        self.assertEqual(review.decide(69.9, {r: 80 for r in review.ROLES}, [], th), "REGENERATE")
        self.assertEqual(review.decide(70, {r: 80 for r in review.ROLES}, [], th), "REVISE")
        self.assertEqual(review.decide(84.9, {r: 85 for r in review.ROLES}, [], th), "REVISE")
        self.assertEqual(review.decide(85, {r: 75 for r in review.ROLES}, [], th), "HUMAN_REVIEW")
        self.assertEqual(review.decide(85, {"domain_expert": 74.9, "collab_designer": 85, "evidence_auditor": 85}, [], th), "REVISE")
        self.assertEqual(review.decide(90, {r: 90 for r in review.ROLES}, [{"issue": "x"}], th), "REVISE")
        self.assertEqual(review.decide(60, {r: 60 for r in review.ROLES}, [{"issue": "x"}], th), "REGENERATE")

    def test_precheck_real_tasks(self):
        tasks = ROOT / "tasks"
        self.assertEqual(review.precheck_task(tasks / "al2618_hardness"), [])
        self.assertEqual(review.precheck_task(tasks / "al2618_repeatability"), [])
        self.assertEqual(review.precheck_task(tasks / "al2618_hightemp"), [])
        smoke = self.root / "smoke"
        write_minimal_task(smoke, not_for_upload=True)
        smoke_errors = " ".join(review.precheck_task(smoke))
        self.assertIn("not_for_upload", smoke_errors)
        draft = self.root / "draft"
        write_minimal_task(draft, not_for_upload=True, placeholder=True, license_ok=False)
        draft_errors = " ".join(review.precheck_task(draft))
        self.assertIn("placeholder content", draft_errors)
        self.assertIn("not_for_upload", draft_errors)

    def test_precheck_leak_detected(self):
        task = self.root / "task"
        (task / "stages" / "1" / "public" / "data").mkdir(parents=True)
        (task / "stages" / "1" / "goal.md").write_text("goal\n", encoding="utf-8")
        (task / "stages" / "1" / "public" / "data" / "a.csv").write_text("LEAK_MARK\n", encoding="utf-8")
        (task / "task.md").write_text("# t\n", encoding="utf-8")
        (task / "acceptance.md").write_text("a\n", encoding="utf-8")
        (task / "provenance.md").write_text("许可：CC-BY-4.0\n", encoding="utf-8")
        (task / "private").mkdir()
        (task / "private" / "reference.md").write_text("ref\n", encoding="utf-8")
        (task / "task.json").write_text(json.dumps({"leak_markers": ["LEAK_MARK"], "not_for_upload": False}), encoding="utf-8")
        for s in (2, 3):
            (task / "stages" / str(s) / "public").mkdir(parents=True)
            (task / "stages" / str(s) / "goal.md").write_text("goal\n", encoding="utf-8")
            (task / "stages" / str(s) / "public" / "x.txt").write_text("x\n", encoding="utf-8")
        errors = " ".join(review.precheck_task(task))
        self.assertIn("public leak", errors)
        self.assertIn("LEAK_MARK", errors)

    def test_parse_role_json_and_score(self):
        payload = role_payload("domain_expert", score=3.0)
        parsed = review.parse_role_json(json.dumps(payload), "domain_expert", self.rubric)
        self.assertEqual(parsed["role_score"], 75.0)
        fenced = "```json\n" + json.dumps(payload) + "\n```"
        self.assertEqual(review.parse_role_json(fenced, "domain_expert", self.rubric)["role_score"], 75.0)
        noisy = "tool diff\n+ {\"tiny\": 1}\n" + json.dumps(payload) + "\nextra"
        self.assertEqual(review.parse_role_json(noisy, "domain_expert", self.rubric)["role_score"], 75.0)

    def test_parse_rejects_missing_or_out_of_range(self):
        payload = role_payload("domain_expert", score=3.0)
        broken = json.loads(json.dumps(payload))
        broken["scores"].pop()
        with self.assertRaises(ValueError):
            review.parse_role_json(json.dumps(broken), "domain_expert", self.rubric)
        broken = json.loads(json.dumps(payload))
        broken["scores"][0]["score"] = 5
        with self.assertRaises(ValueError):
            review.parse_role_json(json.dumps(broken), "domain_expert", self.rubric)
        with self.assertRaises(ValueError):
            review.parse_role_json("not json", "domain_expert", self.rubric)

    def test_aggregate_and_blocker(self):
        results = {r: review.parse_role_json(json.dumps(role_payload(r, 3.4)), r, self.rubric) for r in review.ROLES}
        agg = review.aggregate_results(results, self.rubric)
        self.assertEqual(agg["total"], 85.0)
        self.assertEqual(agg["decision"], "HUMAN_REVIEW")
        results["evidence_auditor"] = review.parse_role_json(json.dumps(role_payload("evidence_auditor", 3.4, blocker=True)), "evidence_auditor", self.rubric)
        agg = review.aggregate_results(results, self.rubric)
        self.assertEqual(agg["decision"], "REVISE")
        self.assertTrue(agg["blockers"])
        with self.assertRaises(ValueError):
            review.aggregate_results({"domain_expert": results["domain_expert"]}, self.rubric)

    def test_fake_full_flow_writes_artifacts(self):
        review_id, round_no = review.next_review_id("demo", self.root / "reviews")
        self.assertTrue(review_id.endswith("-r1"))
        results = {r: review.parse_role_json(json.dumps(role_payload(r, 3.4)), r, self.rubric) for r in review.ROLES}
        manifest = review.build_manifest(
            "demo", review_id, round_no, self.rubric, role_results=results,
            models={r: {"provider": "fake", "model": "fake"} for r in review.ROLES},
            sessions={r: f"sess-{r}" for r in review.ROLES},
        )
        review_dir = self.root / "reviews" / "demo" / review_id
        review.write_review_artifacts(review_dir, manifest, self.rubric)
        for name in ("manifest.json", "verdict.json", "report.md"):
            self.assertTrue((review_dir / name).is_file())
        for role in review.ROLES:
            self.assertTrue((review_dir / "roles" / f"{role}.json").is_file())
        saved = json.loads((review_dir / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["decision"], "HUMAN_REVIEW")
        self.assertFalse(saved["approved_for_roll"])
        self.assertIn("题包评审报告", (review_dir / "report.md").read_text(encoding="utf-8"))
        review_id2, round_no2 = review.next_review_id("demo", self.root / "reviews")
        self.assertEqual(round_no2, 2)
        self.assertTrue(review_id2.endswith("-r2"))

    def test_precheck_pre_reject_manifest(self):
        manifest = review.build_manifest("_smoke", "rid", 1, self.rubric, precheck_errors=["task pack is marked not_for_upload"])
        self.assertEqual(manifest["status"], "pre_reject")
        self.assertEqual(manifest["decision"], "PRE_REJECT")
        self.assertFalse(manifest["approved_for_roll"])

    def _copy_assets(self, task_id="al2618_hardness"):
        root = self.root / "project"
        (root / "tasks").mkdir(parents=True)
        shutil.copytree(ROOT / "tasks" / task_id, root / "tasks" / task_id)
        shutil.copy2(ROOT / "review_rubric.json", root / "review_rubric.json")
        shutil.copytree(ROOT / "prompts", root / "prompts")
        shutil.copy2(ROOT / "config.json", root / "config.json")
        return root

    def test_prepare_role_workspace_readonly(self):
        root = self._copy_assets()
        ws = root / "review_workspaces" / "rid"
        role_dir, files = review.prepare_role_workspace(root / "tasks" / "al2618_hardness", ws, "domain_expert")
        self.assertTrue(any(f.endswith("private/reference.md") for f in files))
        self.assertFalse((role_dir / "pack" / "task.json").exists())
        self.assertEqual((role_dir / "pack" / "task.md").stat().st_mode & 0o222, 0)
        with self.assertRaises(PermissionError):
            (role_dir / "pack" / "task.md").write_text("x", encoding="utf-8")
        audit_dir, _ = review.prepare_role_workspace(root / "tasks" / "al2618_hardness", ws, "evidence_auditor")
        self.assertTrue((audit_dir / "audit").is_dir())
        self.assertEqual((audit_dir / "audit").stat().st_mode & 0o200, 0o200)

    def test_run_review_fake_full_flow(self):
        root = self._copy_assets()
        def fake(role):
            payload = role_payload(role, 3.4)
            parsed = review.parse_role_json(json.dumps(payload), role, self.rubric)
            return parsed, {"role": role, "session_id": f"fake-{role}", "model": {"provider": "fake", "model": "x"}, "elapsed_seconds": 0.1}
        review_dir, manifest, error = review.run_review(
            "al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake
        )
        self.assertIsNone(error)
        self.assertTrue(review_dir.is_dir())
        self.assertEqual(manifest["decision"], "HUMAN_REVIEW")
        self.assertEqual(len(set(manifest["sessions"].values())), 3)
        self.assertFalse(manifest["approved_for_roll"])
        self.assertTrue((review_dir / "report.md").is_file())
        self.assertTrue((root / "vault" / f"{manifest['created_at'][:10]}-al2618_hardness-{manifest['review_id']}.md").is_file())

    def test_run_review_precheck_rejects_smoke(self):
        root = self._copy_assets()
        task_id = "smoke_fixture"
        write_minimal_task(root / "tasks" / task_id, not_for_upload=True)
        called = []
        def fake(role):
            called.append(role)
            raise AssertionError("should not call reviewer")
        review_dir, manifest, error = review.run_review(
            task_id, root=root, obsidian_dir=root / "vault", fake_role_runner=fake
        )
        self.assertIn("precheck failed", error)
        self.assertEqual(manifest["decision"], "PRE_REJECT")
        self.assertEqual(called, [])
        self.assertFalse(manifest["approved_for_roll"])

    def test_round_increment_preserves_history(self):
        root = self._copy_assets()
        counter = {"n": 0}
        def fake(role):
            counter["n"] += 1
            parsed = review.parse_role_json(json.dumps(role_payload(role, 3.4)), role, self.rubric)
            return parsed, {"role": role, "session_id": f"s-{counter['n']}", "model": {"provider": "fake", "model": "x"}}
        d1, m1, e1 = review.run_review("al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake)
        self.assertIsNone(e1)
        acceptance = root / "tasks" / "al2618_hardness" / "acceptance.md"
        acceptance.write_text(acceptance.read_text(encoding="utf-8") + "\n- 修订说明：补充检查。\n", encoding="utf-8")
        d2, m2, e2 = review.run_review("al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake)
        self.assertIsNone(e2)
        self.assertEqual(m1["round"], 1)
        self.assertEqual(m2["round"], 2)
        self.assertNotEqual(m1["review_id"], m2["review_id"])
        self.assertTrue(d1.is_dir() and d2.is_dir())
        old = json.loads((d1 / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(old["round"], 1)
        self.assertNotEqual(set(m1["sessions"].values()), set(m2["sessions"].values()))

    def test_decide_requires_human_review_and_approve(self):
        root = self._copy_assets()
        def fake_low(role):
            parsed = review.parse_role_json(json.dumps(role_payload(role, 3.0)), role, self.rubric)
            return parsed, {"role": role, "session_id": f"low-{role}", "model": {"provider": "fake", "model": "x"}}
        d1, m1, e1 = review.run_review("al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake_low)
        self.assertIsNone(e1)
        self.assertEqual(m1["decision"], "REVISE")
        with self.assertRaises(ValueError):
            review.decide_review(m1["review_id"], "approve", root=root)
        d1b, m1b = review.decide_review(m1["review_id"], "revise", note="补充数值基准", root=root, obsidian_dir=root / "vault")
        self.assertEqual(m1b["status"], "revise_requested")
        self.assertFalse(m1b["approved_for_roll"])
        self.assertIn("补充数值基准", (d1b / "report.md").read_text(encoding="utf-8"))

        def fake_high(role):
            parsed = review.parse_role_json(json.dumps(role_payload(role, 3.4)), role, self.rubric)
            return parsed, {"role": role, "session_id": f"high-{role}", "model": {"provider": "fake", "model": "x"}}
        d2, m2, e2 = review.run_review("al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake_high)
        self.assertIsNone(e2)
        self.assertEqual(m2["decision"], "HUMAN_REVIEW")
        self.assertFalse(m2["approved_for_roll"])
        d2b, m2b = review.decide_review(m2["review_id"], "approve", note="人工复核通过", root=root, obsidian_dir=root / "vault")
        self.assertTrue(m2b["approved_for_roll"])
        self.assertEqual(m2b["status"], "approved")
        self.assertEqual(m2b["human_decision"]["decision"], "approve")
        found_dir, found = review.resolve_review(m2["review_id"], root=root)
        self.assertEqual(found["approved_for_roll"], True)
        self.assertTrue((root / "vault" / f"{m2['created_at'][:10]}-al2618_hardness-{m2['review_id']}.md").is_file())
        with self.assertRaises(ValueError):
            review.decide_review("no-such-review", "reject", root=root)

    def test_run_review_error_is_not_pass(self):
        root = self._copy_assets()
        def fake(role):
            if role == "evidence_auditor":
                raise RuntimeError("auditor timed out")
            parsed = review.parse_role_json(json.dumps(role_payload(role, 4)), role, self.rubric)
            return parsed, {"role": role, "session_id": f"fake-{role}", "model": {"provider": "fake", "model": "x"}}
        review_dir, manifest, error = review.run_review(
            "al2618_hardness", root=root, obsidian_dir=root / "vault", fake_role_runner=fake
        )
        self.assertIn("review error", error)
        self.assertEqual(manifest["decision"], "ERROR")
        self.assertEqual(manifest["status"], "error")
        self.assertFalse(manifest["approved_for_roll"])


if __name__ == "__main__":
    unittest.main()
