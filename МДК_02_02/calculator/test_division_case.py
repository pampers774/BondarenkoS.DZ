"""Регрессионный контракт: 6 обязательных случаев и отрицательный ноль."""
import unittest

from division_case import divide


class EducationalDivisionTests(unittest.TestCase):
    def test_integer_division(self):
        self.assertEqual(divide(8, 2), 4)

    def test_fractional_division(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_negative_numerator(self):
        self.assertEqual(divide(-6, 2), -3)

    def test_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_zero_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)

    def test_negative_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, -0.0)


if __name__ == "__main__":
    unittest.main()
