"""Проверки критериев степени, истории и восстановления после ошибки."""
import unittest
from calculator import run


class AcceptanceTests(unittest.TestCase):
    def scenario(self, entries):
        values = iter(entries)
        output = []
        history = run(lambda _: next(values), output.append)
        return history, output

    def test_power_from_interface(self):
        history, output = self.scenario(["2", "3", "**", "q"])
        self.assertEqual(history, ["2.0 ** 3.0 = 8.0"])
        self.assertIn("Результат: 8.0", output)

    def test_power_negative_exponent_from_interface(self):
        history, output = self.scenario(["2", "-2", "**", "q"])
        self.assertEqual(history, ["2.0 ** -2.0 = 0.25"])
        self.assertIn("Результат: 0.25", output)

    def test_failed_operation_not_recorded(self):
        history, output = self.scenario(["5", "0", "/", "h", "q"])
        self.assertEqual(history, [])
        self.assertIn("История пуста", output)

    def test_history_order(self):
        history, output = self.scenario(["2", "3", "+", "8", "2", "/", "h", "q"])
        self.assertEqual(history, ["2.0 + 3.0 = 5.0", "8.0 / 2.0 = 4.0"])
        self.assertIn("\n".join(history), output)

    def test_input_error_then_success(self):
        history, output = self.scenario(["bad", "2", "3", "+", "q"])
        self.assertEqual(history, ["2.0 + 3.0 = 5.0"])
        self.assertTrue(any(x.startswith("Ошибка:") for x in output))
