"""Новые граничные тесты для повышения порога покрытия."""
import unittest
from calculator import parse_number, run


class AdditionalBoundaryTests(unittest.TestCase):
    def test_scientific_notation(self):
        self.assertEqual(parse_number(" 1e-3 "), 0.001)

    def test_nonfinite_cli_recovers(self):
        entries = iter(["nan", "3", "2", "-", "q"])
        output = []
        history = run(lambda _: next(entries), output.append)
        self.assertEqual(history, ["3.0 - 2.0 = 1.0"])
        self.assertTrue(any("конечное число" in x for x in output))
