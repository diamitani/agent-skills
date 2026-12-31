import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/build-loop/scripts"))
import loop


class Loop(unittest.TestCase):
    def make(self, cmd):
        d = Path(tempfile.mkdtemp())
        (d / "checks.json").write_text(json.dumps({"checks": [{"name": "c", "run": cmd}]}))
        return d

    def run_in(self, d):
        return loop.main(["check", "--dir", str(d)])

    def test_pass(self):
        self.assertEqual(self.run_in(self.make("true")), 0)

    def test_same_failure_twice_holds_and_stays_held(self):
        d = self.make("echo broken; false")
        self.assertEqual([self.run_in(d) for _ in range(3)], [1, 2, 2])

    def test_three_different_failures_hold(self):
        d = self.make("cat f; false")
        codes = []
        for text in ("a", "b", "c"):
            Path("f").write_text(text)
            codes.append(self.run_in(d))
        Path("f").unlink()
        self.assertEqual(codes, [1, 1, 2])

    def test_no_checks_holds(self):
        d = Path(tempfile.mkdtemp())
        (d / "checks.json").write_text('{"checks": []}')
        self.assertEqual(self.run_in(d), 2)


if __name__ == "__main__":
    unittest.main()
