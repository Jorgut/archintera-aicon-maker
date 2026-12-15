import json, os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import icon_audit as ia

GOOD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><title>Sun</title><circle cx="12" cy="12" r="4"/></svg>'
BAD = '<svg fill="#ffffff"><rect id="a" width="9" height="9"/><rect id="a" width="4" height="4"/></svg>'

class Audit(unittest.TestCase):
    def checks(self, svg): return {f["check"] for f in ia.audit_one(svg, "x.svg")[0]}
    def test_good_icon_clean(self): self.assertEqual(self.checks(GOOD), set())
    def test_bad_icon_flagged(self):
        self.assertTrue({"viewBox", "duplicate-id", "hardcoded-white"} <= self.checks(BAD))
    def test_profile_detects_library_and_stroke(self):
        with tempfile.TemporaryDirectory() as d:
            json.dump({"dependencies": {"lucide-react": "^1"}}, open(os.path.join(d, "package.json"), "w"))
            open(os.path.join(d, "sun.svg"), "w").write(GOOD)
            p = ia.profile(d)
            self.assertEqual(p["libraries"][0]["library"], "lucide")
            self.assertEqual(p["dominant_stroke_width"], "2")
            self.assertEqual(p["existing_icons"], ["sun"])
    def test_cli_exit_code_and_gallery(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "bad.svg"), "w").write(BAD)
            g = os.path.join(d, "g.html")
            r = subprocess.run([sys.executable, ia.__file__, d, "--gallery", g],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertIn("squint", open(g).read())

if __name__ == "__main__": unittest.main()
