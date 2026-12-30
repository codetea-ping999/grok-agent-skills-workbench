import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ResearchProductionAnnexTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / "research-production-skills.lock.json").read_text())["items"]
        self.by_id = {r["id"]: r for r in self.rows}

    def test_exact_five_and_baseline_unchanged(self):
        self.assertEqual(set(self.by_id), {"aris", "geo-seo", "drawio", "remotion", "asu"})
        self.assertEqual(len(self.rows), 5)
        self.assertEqual(len(json.loads((ROOT / "sources.lock.json").read_text())["items"]), 18)

    def test_fixed_evidence_and_skill_paths(self):
        for r in self.rows:
            self.assertRegex(r["repository"], r"^https://github\.com/[\w.-]+/[\w.-]+$")
            self.assertRegex(r["commit"], r"^[0-9a-f]{40}$")
            self.assertEqual(r["readme_path"], "README.md")
            for s in r["skill_paths"]:
                self.assertTrue(s.endswith("/SKILL.md"))
                self.assertNotIn("..", s)

    def test_grok_distinctions(self):
        self.assertEqual(self.by_id["aris"]["grok_route"], "reviewer-mcp-only")
        self.assertEqual(self.by_id["remotion"]["grok_route"], "build-documented")
        self.assertEqual(sum(r["grok_route"] == "unconfirmed" for r in self.rows), 3)
        self.assertTrue(all(r["runtime_tested"] is False for r in self.rows))

    def test_licenses_not_assumed(self):
        self.assertEqual(self.by_id["drawio"]["license"], "LicenseRef-MITNC-1.0")
        self.assertEqual(self.by_id["remotion"]["license"], "UNCONFIRMED")
        self.assertIsNone(self.by_id["remotion"]["license_path"])

    def test_documented_per_item_and_linked(self):
        doc = (ROOT / "docs/RESEARCH_AND_PRODUCTION_SKILLS.md").read_text()
        for r in self.rows:
            self.assertIn(r["repository"] + "/blob/" + r["commit"] + "/README.md", doc)
            self.assertTrue(r["evaluation_gate"])
        for name in ("README.md", "README.ja.md"):
            self.assertIn("docs/RESEARCH_AND_PRODUCTION_SKILLS.md", (ROOT / name).read_text())

if __name__ == "__main__":
    unittest.main()
