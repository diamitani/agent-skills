import json, sys, tempfile, unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/sales-personalized-outreach-drafting/scripts"))
import check_drafts as c

GOOD = {"to": "a@example.com", "subject": "Your new venue", "verified": "valid",
        "body": "Saw you opened a second room. Is booking a headache yet? Reply no and I won't write again.",
        "signal_url": "https://example.com/news", "signal_date": date.today().isoformat(),
        "facts": ["opened a second room"], "source_text": "The club opened a second room this week."}


class Checks(unittest.TestCase):
    def run_on(self, drafts, *args):
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
            f.write("\n".join(json.dumps(d) for d in drafts))
        return c.main([f.name, *args])

    def test_good_passes(self):
        self.assertEqual(self.run_on([GOOD]), 0)

    def test_bad_drafts_fail(self):
        for change in ({"verified": ""}, {"facts": ["sold 900 tickets"]}, {"body": "Hi {{name}}, reply no."},
                       {"signal_date": "2024-01-01"}, {"body": "Buy now."}):
            self.assertEqual(self.run_on([{**GOOD, **change}]), 1, change)

    def test_duplicate_and_cap(self):
        self.assertEqual(self.run_on([GOOD, GOOD]), 1)
        self.assertEqual(self.run_on([GOOD], "--sent-today", "250"), 1)


if __name__ == "__main__":
    unittest.main()
