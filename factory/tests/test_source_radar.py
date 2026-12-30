import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import source_radar as sr  # noqa: E402


class TestSourceRadar(unittest.TestCase):
    def setUp(self):
        self.record = {
            "id": 123,
            "metadata": {
                "title": "Demo dataset",
                "license": {"id": "cc-by-4.0"},
                "creators": [{"name": "Alice"}, {"name": "Bob"}],
                "related_identifiers": [
                    {"relation": "isSupplementedBy", "identifier": "10.1016/j.demo.2022.001"}
                ],
            },
            "files": [{"key": "data.csv", "size": 1000}],
        }
        self.paper = {
            "type": "article",
            "title": "Demo paper",
            "authorships": [{"author": {"display_name": "Alice"}}],
        }
        self.notes = {"binding_verified": True, "research_article": True, "mechanistic_insight": True, "stage_capacity": True}

    def test_binding_relations(self):
        rels = sr.binding_relations(self.record, "10.1016/j.demo.2022.001")
        self.assertEqual(len(rels), 1)
        self.assertEqual(rels[0]["relation"], "isSupplementedBy")
        self.assertEqual(sr.binding_relations(self.record, "10.1016/other"), [])

    def test_gates_pass(self):
        report = sr.evaluate_gates(self.record, "10.1016/j.demo.2022.001", self.paper, notes=self.notes, scores={"authority": 10})
        self.assertTrue(report["hard_gates_passed"])
        self.assertEqual(report["score_total"], 10.0)

    def test_gate_fails_without_license_or_notes(self):
        rec = {"id": 1, "metadata": {"license": {"id": "proprietary"}, "related_identifiers": [], "creators": []}, "files": []}
        report = sr.evaluate_gates(rec, "10.0/x", {"type": "review"}, notes={})
        self.assertFalse(report["hard_gates_passed"])
        self.assertFalse(report["gates"]["open_license"])
        self.assertFalse(report["gates"]["mechanistic_insight"])
        self.assertFalse(report["gates"]["binding"])

    def test_write_source_card(self):
        report = sr.evaluate_gates(self.record, "10.1016/j.demo.2022.001", self.paper, notes=self.notes, scores={"authority": 10})
        with tempfile.TemporaryDirectory() as d:
            card = sr.write_source_card(report, d)
            self.assertTrue(Path(card).is_file())
            self.assertTrue((Path(d) / "source_scorecard.json").is_file())


if __name__ == "__main__":
    unittest.main()
