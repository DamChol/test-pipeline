"""
TDD RED tests for mod(a, b) — modulo operation.
Division algorithm: a = b * q + r, where 0 <= r < |b|
"""
import unittest
from calc import mod  # RED: mod does not exist yet -> FAIL


class TestModuloBasic(unittest.TestCase):
    """Given two positive ints, When mod, Then remainder."""

    def test_basic_remainder(self):
        """Given 10, 3 -> mod = 1"""
        self.assertEqual(mod(10, 3), 1)

    def test_exact_division(self):
        """Given 12, 4 -> mod = 0"""
        self.assertEqual(mod(12, 4), 0)

    def test_dividend_smaller_than_divisor(self):
        """Given 3, 5 -> mod = 3"""
        self.assertEqual(mod(3, 5), 3)

    def test_zero_dividend(self):
        """Given 0, 5 -> mod = 0"""
        self.assertEqual(mod(0, 5), 0)


class TestModuloNegative(unittest.TestCase):
    """Given negative operands, When mod, Then mathematical modulo (always non-negative)."""

    def test_negative_dividend(self):
        """Given -1, 3 -> mod = 2 (not -1)"""
        self.assertEqual(mod(-1, 3), 2)

    def test_negative_dividend_2(self):
        """Given -10, 3 -> mod = 2"""
        self.assertEqual(mod(-10, 3), 2)

    def test_negative_divisor(self):
        """Given 7, -3 -> mod = 1"""
        self.assertEqual(mod(7, -3), 1)

    def test_both_negative(self):
        """Given -7, -3 -> mod = 2"""
        self.assertEqual(mod(-7, -3), 2)


class TestModuloFloats(unittest.TestCase):
    """Given float operands, When mod, Then float remainder."""

    def test_float_remainder(self):
        """Given 5.5, 2 -> mod = 1.5"""
        self.assertAlmostEqual(mod(5.5, 2), 1.5)

    def test_float_exact(self):
        """Given 6.0, 2.0 -> mod = 0.0"""
        self.assertAlmostEqual(mod(6.0, 2.0), 0.0)


class TestModuloEdgeCases(unittest.TestCase):
    """Edge cases: division by zero, large numbers, identity."""

    def test_division_by_zero(self):
        """Given 5, 0 -> ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            mod(5, 0)

    def test_large_numbers(self):
        """Given 1_000_000, 999 -> mod = 1"""
        self.assertEqual(mod(1_000_000, 999), 1)

    def test_identity(self):
        """Given 1, 1 -> mod = 0"""
        self.assertEqual(mod(1, 1), 0)


if __name__ == "__main__":
    unittest.main()
