"""Exact checks. Run from the repository root with python -I -B -m unittest discover -s tests."""
import runpy
import tempfile
import unittest
from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
MODULE = runpy.run_path(str(EXAMPLES / "twinkle.py"))
boxes, paired = MODULE["boxes"], MODULE["paired"]


class Tests(unittest.TestCase):
    def test_signal(self):
        for i in range(50, 101):
            p = Fraction(i, 100)
            result = boxes(p)
            self.assertEqual(result["answer from cue"], Fraction(1, 2))
            self.assertEqual(result["best fixed box"], Fraction(3, 4))
            self.assertEqual(result["follow cue"], (1 + p) / 2)
            self.assertEqual(result["best early rule"], (1 + p) / 2)
            self.assertEqual(result["late read if available"], 1)

    def test_invalid_reliability(self):
        for p in (Fraction(1, 4), Fraction(5, 4)):
            with self.assertRaises(ValueError):
                boxes(p)

    def test_example(self):
        result = paired(EXAMPLES / "decisions.csv", EXAMPLES / "outcomes.csv")
        self.assertEqual(result["mark"], Fraction(6, 8))
        self.assertEqual(result["baseline"], Fraction(5, 8))
        self.assertEqual(result["mark minus baseline"], Fraction(1, 8))
        self.assertEqual(result["oracle gain over fixed"], Fraction(2, 8))

    def test_invalid_pairs(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / "a", Path(d) / "b"
            a.write_text("id,mark,baseline\nx,L,R\n", encoding="utf8")
            for data in ("", "x,0,1\nx,1,0", "y,0,0", "x,0,2", "x,0", ",1,1"):
                b.write_text("id,L,R\n" + data, encoding="utf8")
                with self.assertRaises(ValueError):
                    paired(a, b)

    def test_oracle_and_refinement(self):
        # Four possible binary outcome pairs on five equally weighted cases.
        for rows in product(((0, 0), (0, 1), (1, 0), (1, 1)), repeat=5):
            left, right = map(sum, zip(*rows))
            oracle = sum(max(row) for row in rows)
            self.assertEqual(oracle - max(left, right),
                             min(rows.count((1, 0)), rows.count((0, 1))))
            for groups in ((0, 0, 0, 0, 0), (0, 0, 0, 1, 1), (0, 1, 2, 0, 2)):
                cells = [[r - l for (l, r), j in zip(rows, groups) if j == i]
                         for i in set(groups)]
                coarse = left + sum(max(0, sum(c)) for c in cells)
                fine = left + sum(max(0, r - l) for l, r in rows)
                self.assertEqual(2 * (fine - coarse), sum(
                    sum(abs(x) for x in c) - abs(sum(c)) for c in cells))
                self.assertEqual(fine > coarse, any(min(c) < 0 < max(c) for c in cells))


if __name__ == "__main__":
    unittest.main()
