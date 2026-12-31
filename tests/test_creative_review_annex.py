import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class CreativeReviewAnnexTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"creative-review-skills.lock.json").read_text())
        self.rows=self.data["items"]
        self.ids={r["id"]:r for r in self.rows}
    def test_scope(self):
        self.assertEqual(len(self.rows),7)
        self.assertEqual(set(self.ids),{"animation-engine","illustrate","archlayers-skill","iris","not-just-x","better-microcopy","skillblock"})
        self.assertEqual({r["id"] for r in self.data["cross_references"]},{"cinematic-scroll","walk-in-skill","viral-hook-launch"})
        self.assertEqual(len(json.loads((ROOT/"sources.lock.json").read_text())["items"]),18)
        self.assertEqual(len(json.loads((ROOT/"research-production-skills.lock.json").read_text())["items"]),5)
    def test_pins(self):
        for r in self.rows+self.data["cross_references"]:
            self.assertRegex(r["commit"],r"^[0-9a-f]{40}$")
        for r in self.rows:
            self.assertTrue(all(p.endswith("SKILL.md") for p in r["skill_paths"]))
            self.assertIs(r["runtime_tested"],False)
    def test_license(self):
        self.assertEqual(self.ids["animation-engine"]["license"],"Apache-2.0")
        self.assertEqual(self.ids["better-microcopy"]["license"],"0BSD")
        self.assertEqual(sum(r["license"]=="MIT" for r in self.rows),5)
    def test_host(self):
        self.assertEqual(self.ids["iris"]["grok_route"],"build-install-documented")
        self.assertEqual(sum(r["grok_route"]=="unconfirmed" for r in self.rows),6)
    def test_review_not_bypass(self):
        self.assertIn("Not a security guarantee",self.ids["skillblock"]["evaluation_gate"])
        self.assertIn("no voice, music",self.ids["animation-engine"]["evaluation_gate"])
    def test_documented(self):
        doc=(ROOT/"docs/CREATIVE_REVIEW_SKILLS.md").read_text()
        for r in self.rows:
            self.assertIn(r["repository"]+"/blob/"+r["commit"]+"/"+r["readme_path"],doc)
        for f in ("README.md","README.ja.md"):
            self.assertIn("docs/CREATIVE_REVIEW_SKILLS.md",(ROOT/f).read_text())
if __name__=="__main__":unittest.main()
