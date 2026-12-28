"""Exercise reporting and fail-closed check paths using synthetic data only."""
from copy import deepcopy
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import iteration_usage
import verify


class VerificationTests(unittest.TestCase):
    def setUp(self):
        self.laws = json.loads((verify.FOLDER / "laws.json").read_text())
        self.text = (verify.ROOT / "LAWS.md").read_text()

    def test_dependencies(self):
        self.assertIn("sharing", verify.dependencies(self.laws["laws"], "L-019"))
        self.assertNotIn("fair", verify.dependencies(self.laws["laws"], "L-018"))

    def test_cycle(self):
        self.laws["laws"]["L-018"]["uses"] = ["L-019"]
        with self.assertRaisesRegex(ValueError, "Circular"):
            verify.validate(self.laws, self.text)

    def test_incomplete_registry(self):
        with self.assertRaisesRegex(ValueError, "Law IDs"):
            verify.validate(self.laws, self.text + "\n## L-999 · New law\n")
        self.laws["laws"]["L-019"]["proofs"] = []
        with self.assertRaisesRegex(ValueError, "proof/status mismatch"):
            verify.validate(self.laws, self.text)

    def test_axioms(self):
        name = "Universe.some_claim"
        base = f"'{name}' depends on axioms: "
        verify.audit(base + "[Classical.choice, propext, Quot.sound]", [name])
        for bad in ("", base + "[sorryAx]", base + "[unreviewed]", base + "[Lean.trustCompiler]"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify.audit(bad, [name])


class UsageTests(unittest.TestCase):
    def setUp(self):
        self.start = dict(sample="2026-01-01T01:00:00Z", tokens=1000,
                          input_tokens=900, cached_input_tokens=400, output_tokens=100,
                          primary=dict(used_percent=1, window_minutes=10080, resets_at=10))
        self.end = deepcopy(self.start)
        self.end.update(sample="2026-01-01T02:00:00Z", tokens=1400, input_tokens=1200,
                        cached_input_tokens=600, output_tokens=200)
        self.end["primary"]["used_percent"] = 3

    def test_counts_do_not_double_count_cache(self):
        lines = iteration_usage.compare(self.start, self.end)
        self.assertIn("200 cached input, 100 uncached input, 100 output", lines[-1])
        self.assertIn("+2.00 percentage points", lines[1])
        self.assertIn("+400", lines[2])

    def test_reset_or_old_baseline(self):
        self.end["primary"]["resets_at"] = 100
        del self.start["cached_input_tokens"]
        lines = iteration_usage.compare(self.start, self.end)
        self.assertIn("unavailable", lines[1])
        self.assertEqual(len(lines), 3)

    def test_midpoint_does_not_close_run(self):
        with TemporaryDirectory() as tmp:
            thread = "12345678-1234-1234-1234-123456789012"
            root = Path(tmp) / "universe-usage" / thread
            root.mkdir(parents=True)
            record = root / "baseline.json"
            original = json.dumps({"start": self.start})
            record.write_text(original)
            with patch.dict("os.environ", CODEX_THREAD_ID=thread), \
                    patch("pathlib.Path.glob", side_effect=[[Path("dummy")], [record]]), \
                    patch.object(iteration_usage, "reading", return_value=self.end), \
                    patch("subprocess.check_output", return_value=tmp), patch("builtins.print"):
                iteration_usage.main("status")
            self.assertEqual(record.read_text(), original)


if __name__ == "__main__":
    unittest.main()
