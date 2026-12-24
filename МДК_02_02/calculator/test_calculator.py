"""Проверки арифметики, ввода, границ и интерактивного цикла."""
import unittest

from calculator import (
    add, calculate, multiply, parse_number, power, run,
    show_division, show_sum, subtract,
)


class ArithmeticTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(2, 3), -1)

    def test_multiply(self):
        self.assertEqual(multiply(-2, 3), -6)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_power_zero_exponent(self):
        self.assertEqual(power(5, 0), 1)

    def test_power_negative_exponent(self):
        self.assertAlmostEqual(power(2, -2), 0.25)

    def test_power_zero_negative_exponent(self):
        with self.assertRaises(ZeroDivisionError):
            power(0, -1)

    def test_dispatch(self):
        for symbol, expected in [("+", 5), ("-", -1), ("*", 6),
                                 ("/", 2 / 3), ("**", 8)]:
            with self.subTest(symbol=symbol):
                self.assertAlmostEqual(calculate(2, 3, symbol), expected)

    def test_unknown_operation(self):
        with self.assertRaisesRegex(ValueError, "Неизвестная"):
            calculate(1, 2, "%")


class InputTests(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(parse_number(" 12 "), 12.0)

    def test_decimal_comma(self):
        self.assertEqual(parse_number("1,5"), 1.5)

    def test_decimal_dot(self):
        self.assertEqual(parse_number("-1.5"), -1.5)

    def test_text(self):
        with self.assertRaises(ValueError):
            parse_number("текст")

    def test_empty(self):
        with self.assertRaises(ValueError):
            parse_number("")

    def test_nonfinite(self):
        for text in ("nan", "inf", "-inf", "1e999"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_number(text)


class PresentationTests(unittest.TestCase):
    def test_show_sum(self):
        self.assertEqual(show_sum(2, 3), "Результат: 5")

    def test_show_division(self):
        self.assertEqual(show_division(7, 2), "Результат: 3.5")

    def test_show_division_zero(self):
        with self.assertRaises(ZeroDivisionError):
            show_division(5, 0)


class CLITests(unittest.TestCase):
    def drive(self, values):
        iterator = iter(values)
        output = []

        def read(_prompt):
            value = next(iterator)
            if isinstance(value, BaseException):
                raise value
            return value

        history = run(read, output.append)
        return history, output

    def test_quit(self):
        history, output = self.drive([" Q "])
        self.assertEqual(history, [])
        self.assertIn("Калькулятор", output[0])

    def test_calculation_and_history(self):
        history, output = self.drive(["h", "2", "3", "+", "h", "q"])
        self.assertEqual(history, ["2.0 + 3.0 = 5.0"])
        self.assertIn("История пуста", output)
        self.assertIn("Результат: 5.0", output)
        self.assertIn(history[0], output)

    def test_errors_do_not_stop_loop(self):
        history, output = self.drive([
            "текст", "5", "0", "/", "1", "2", "?",
            "2", "3", "+", "q",
        ])
        self.assertEqual(len(history), 1)
        self.assertEqual(sum(x.startswith("Ошибка:") for x in output), 3)
        self.assertIn("Результат: 5.0", output)

    def test_end_of_input(self):
        history, output = self.drive([EOFError()])
        self.assertEqual(history, [])
        self.assertIn("Завершение ввода", output)

    def test_interrupt(self):
        history, output = self.drive([KeyboardInterrupt()])
        self.assertEqual(history, [])
        self.assertIn("Завершение ввода", output)

    def test_overflow(self):
        history, output = self.drive(["1e308", "2", "**", "q"])
        self.assertEqual(history, [])
        self.assertTrue(any(x.startswith("Ошибка:") for x in output))


if __name__ == "__main__":
    unittest.main()
