"""Характеризационные тесты до и после выделения форматирования истории."""
import unittest
from calculator import run


class HistoryPresentationTests(unittest.TestCase):
    def messages(self, entries):
        values = iter(entries)
        output = []
        run(lambda _: next(values), output.append)
        return output

    def test_empty(self):
        self.assertIn("История пуста", self.messages(["h", "q"]))

    def test_one_entry(self):
        output = self.messages(["2", "3", "+", "h", "q"])
        self.assertIn("2.0 + 3.0 = 5.0", output)

    def test_two_entries(self):
        output = self.messages(["2", "3", "+", "4", "2", "/", "h", "q"])
        self.assertIn("2.0 + 3.0 = 5.0\n4.0 / 2.0 = 2.0", output)
