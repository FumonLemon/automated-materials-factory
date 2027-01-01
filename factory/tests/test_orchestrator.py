import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import orchestrator as core  # noqa: E402


def make_config(runs_dir):
    return {
        "models": {"scientist": {"provider": "p", "model": "m1"}, "researcher": {"provider": "p", "model": "m2"}},
        "max_turns": 40,
        "runs_dir": str(runs_dir),
        "stages": 3,
    }


class TestScientistProtocol(unittest.TestCase):
    def test_three_valid_samples(self):
        cases = [
            ("ASK", "追问", "为什么硬度在长时间时效后下降？请检查是否为过时效。"),
            ("ADVANCE", "推进", "阶段目标已达成，进入下一阶段。"),
            ("STOP", "停止", ""),
        ]
        for action, intent, msg in cases:
            out = core.parse_scientist_output(json.dumps({"action": action, "intent": intent, "message": msg}, ensure_ascii=False))
            self.assertEqual(out["action"], action)
            self.assertEqual(out["intent"], intent)
            self.assertEqual(out["message"], msg)

    def test_bad_json_degrades_to_ask(self):
        out = core.parse_scientist_output("我觉得下一步应该检查一下数据里的异常值")
        self.assertEqual(out["action"], "ASK")
        self.assertIn("异常值", out["message"])

    def test_malformed_json_protocol_output_raises(self):
        bad = '{"action": "ADVANCE", "intent": "推进", "message": "这里"有未转义引号"}'
        with self.assertRaises(core.ScientistProtocolError):
            core.parse_scientist_output(bad)

    def test_missing_message_is_invalid(self):
        with self.assertRaises(core.ScientistProtocolError):
            core.parse_scientist_output('{"action":"ASK","intent":"追问","message":""}')

    def test_banned_message_is_invalid(self):
        with self.assertRaises(core.ScientistProtocolError):
            core.parse_scientist_output('{"action":"ASK","intent":"追问","message":"继续"}')

    def test_non_json_dict_is_validated(self):
        out = core.parse_scientist_output(json.dumps({"action": "ASK", "intent": "验证", "message": "请复现这个结果。"}))
        self.assertEqual(out["action"], "ASK")


class TestRunLifecycle(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.config = make_config(self.root / "runs")

    def tearDown(self):
        self.tmp.cleanup()

    def test_ask_advance_stop(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        scientist = core.FakeScientist(
            [
                {"action": "ASK", "intent": "追问", "message": "请读取数据并给出初步结果。"},
                {"action": "ASK", "intent": "验证", "message": "请检查重复实验数据是否支持这个结论。"},
                {"action": "ADVANCE", "intent": "推进", "message": "进入下一阶段。"},
                {"action": "STOP", "intent": "停止", "message": ""},
            ]
        )
        orch = core.Orchestrator(run_dir, scientist, core.FakeResearcher(), max_turns=10)
        manifest = orch.run()
        self.assertEqual(manifest["status"], "done")
        self.assertEqual(manifest["turns"], 2)
        self.assertEqual(manifest["stage"], 2)
        self.assertEqual(manifest["stop_reason"], "stop")
        self.assertIn("notes.md", manifest["files"])
        for field in core.MANIFEST_FIELDS:
            self.assertIn(field, manifest)
        lines = (run_dir / "logs" / "transcript.jsonl").read_text(encoding="utf-8").strip().splitlines()
        self.assertEqual(len(lines), 4)  # 2 turns + advance + stop
        self.assertTrue(all(json.loads(line) for line in lines))

    def test_max_turns_stops(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        class AlwaysAsk:
            def __call__(self, context):
                return {"action": "ASK", "intent": "追问", "message": f"请检查第 {context['turn'] + 1} 个指标并写出报告。"}
        manifest = core.Orchestrator(run_dir, AlwaysAsk(), core.FakeResearcher(), max_turns=2).run()
        self.assertEqual(manifest["status"], "done")
        self.assertEqual(manifest["turns"], 2)
        self.assertEqual(manifest["stop_reason"], "max_turns")

    def test_researcher_failure_marks_failed(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        def boom(context):
            raise RuntimeError("model exploded")
        with self.assertRaises(RuntimeError):
            core.Orchestrator(run_dir, core.FakeScientist(), boom, max_turns=3).run()
        manifest = core.read_manifest(run_dir)
        self.assertEqual(manifest["status"], "failed")
        self.assertIn("RuntimeError: model exploded", manifest["error"])

    def test_run_dirs_isolated_and_unique(self):
        run_dir1, m1 = core.create_run("_smoke", self.config, root=self.root)
        run_dir2, m2 = core.create_run("_smoke", self.config, root=self.root)
        self.assertNotEqual(m1["run_id"], m2["run_id"])
        self.assertNotEqual(run_dir1, run_dir2)
        for sub in ("workspace", "control", "logs"):
            self.assertTrue((run_dir1 / sub).is_dir())
            self.assertTrue((run_dir2 / sub).is_dir())

    def test_duplicate_message_detection(self):
        self.assertTrue(core.is_duplicate_message("请检查这批数据是否存在异常值？", ["请检查这批数据是否存在异常值？"]))
        self.assertFalse(core.is_duplicate_message("请检查另一批数据是否存在异常值？", ["请检查这批数据是否存在异常值？"]))

    def test_stage_requires_min_turns_before_advance(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        scientist = core.FakeScientist([
            {"action": "ADVANCE", "intent": "推进", "message": "进入下一阶段。"},
            {"action": "ASK", "intent": "追问", "message": "请读取数据并给出初步结果。"},
            {"action": "ASK", "intent": "验证", "message": "请根据上一轮数值复算并说明口径。"},
            {"action": "ADVANCE", "intent": "推进", "message": "进入下一阶段。"},
            {"action": "STOP", "intent": "停止", "message": ""},
        ])
        manifest = core.Orchestrator(run_dir, scientist, core.FakeResearcher(), max_turns=10).run()
        self.assertEqual(manifest["turns"], 2)
        self.assertEqual(manifest["stage"], 2)
        events = [json.loads(line) for line in (run_dir / "logs" / "transcript.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len([e for e in events if e.get("event") == "advance"]), 1)
        self.assertEqual(len([e for e in events if e.get("event") == "turn"]), 2)

    def test_long_scientist_message_is_retried(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        ctxs = []

        class Sci:
            def __init__(self):
                self.i = 0
                self.steps = [
                    {"action": "ASK", "intent": "追问", "message": "很长的消息" * 200},
                    {"action": "ASK", "intent": "追问", "message": "请读取 data/a.csv，报告均值与样本量。"},
                    {"action": "STOP", "intent": "停止", "message": ""},
                ]

            def __call__(self, ctx):
                ctxs.append(dict(ctx))
                step = self.steps[min(self.i, len(self.steps) - 1)]
                self.i += 1
                return dict(step)

        manifest = core.Orchestrator(run_dir, Sci(), core.FakeResearcher(), max_turns=5).run()
        self.assertEqual(manifest["turns"], 1)
        self.assertTrue(any("message too long" in (c.get("retry_reason") or "") for c in ctxs))

    def test_followup_limit_is_larger_than_first_turn(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        ctxs = []

        class Sci:
            def __init__(self):
                self.i = 0
                self.steps = [
                    {"action": "ASK", "intent": "追问", "message": "请读取数据并给出初步结果。"},
                    {"action": "ASK", "intent": "质疑", "message": "请核对上一轮数值。" * 100},
                    {"action": "ASK", "intent": "质疑", "message": "请核对另一项数值。" * 150},
                    {"action": "ASK", "intent": "验证", "message": "请把核对后的结果整理成证据表。"},
                    {"action": "STOP", "intent": "停止", "message": ""},
                ]

            def __call__(self, ctx):
                ctxs.append(dict(ctx))
                step = self.steps[min(self.i, len(self.steps) - 1)]
                self.i += 1
                return dict(step)

        manifest = core.Orchestrator(run_dir, Sci(), core.FakeResearcher(), max_turns=10).run()
        self.assertEqual(manifest["turns"], 3)
        self.assertTrue(any("follow-up message too long" in (c.get("retry_reason") or "") for c in ctxs))
        self.assertFalse(any("message too long" in (c.get("retry_reason") or "") and "follow-up" not in (c.get("retry_reason") or "") for c in ctxs))

    def test_hidden_overlap_detects_copy(self):
        hidden = "参考结论：P3T 在 140 °C 最慢是因为 prefactor 补偿抵消了低 Ea。"
        self.assertGreaterEqual(core.hidden_overlap_ratio(hidden, [hidden]), 0.9)
        self.assertLess(core.hidden_overlap_ratio("请先分析 DMA 数据并给出 Tg 表。", [hidden]), 0.1)

    def test_scientist_hidden_copy_is_retried(self):
        run_dir, _ = core.create_run("_smoke", self.config, root=self.root)
        hidden = "参考结论：P3T 在 140 °C 最慢是因为 prefactor 补偿抵消了低 Ea。"

        class FakeTask:
            meta = {"leak_markers": []}

            def copy_public(self, stage, workspace):
                return []

            def goal(self, stage):
                return "goal"

            def reference(self):
                return hidden

            def acceptance(self):
                return "验收要求"

            def public_files(self, stage):
                return ["data/a.csv"]

        class Sci:
            def __init__(self):
                self.i = 0
                self.steps = [
                    {"action": "ASK", "intent": "追问", "message": hidden},
                    {"action": "ASK", "intent": "追问", "message": "请分析 DMA 数据里的 Tg 与松弛时间。"},
                    {"action": "STOP", "intent": "停止", "message": ""},
                ]

            def __call__(self, ctx):
                step = self.steps[min(self.i, len(self.steps) - 1)]
                self.i += 1
                return dict(step)

        manifest = core.Orchestrator(run_dir, Sci(), core.FakeResearcher(), max_turns=5, task=FakeTask()).run()
        self.assertEqual(manifest["turns"], 1)
        events = [json.loads(line) for line in (run_dir / "logs" / "transcript.jsonl").read_text(encoding="utf-8").splitlines()]
        turn = [e for e in events if e.get("event") == "turn"][0]
        self.assertNotEqual(turn["user_message"], hidden)
        self.assertIn("DMA", turn["user_message"])


if __name__ == "__main__":
    unittest.main()
