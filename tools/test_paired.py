"""Run from the repository root with python3 -m unittest discover -s tools."""
from io import StringIO
from itertools import product
import unittest

from paired import summarize


HEADER = "case,seed,metric,baseline,candidate\n"


class PairedTests(unittest.TestCase):
    def test_all_short_sequences(self):
        for n in range(1, 6):
            for pairs in product(("00", "01", "10", "11"), repeat=n):
                rows = "".join(f"c{i},42,test,{a},{b}\n"
                               for i, (a, b) in enumerate(pairs))
                result = list(summarize(StringIO(HEADER + rows)))[-1].split("|")
                base = sum(int(t[0]) for t in pairs)
                candidate = sum(int(t[1]) for t in pairs)
                expected = [n, base, candidate]
                expected.extend(pairs.count(x) for x in ("01", "10", "11", "00"))
                self.assertEqual(list(map(int, result[2:9])), expected)
                self.assertEqual(result[9].strip(), f"{100 * (candidate-base)/n:+.2f}")

    def test_invalid_inputs(self):
        for body in ("", "a,1,m,1,", "a,1,m,2,1", "a,1,m,1,1\na,1,m,1,0"):
            with self.assertRaises(ValueError):
                list(summarize(StringIO(HEADER + body)))

    def test_separate_metrics(self):
        table = list(summarize(StringIO(HEADER + "a,1,m,1,0\na,1,n,0,1")))
        self.assertIn("-100.00", table[2])
        self.assertIn("+100.00", table[3])
