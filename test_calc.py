import unittest
from calc import add, multiply, divide  # multiply jeszcze nie istnieje -> RED


class TestCalc(unittest.TestCase):
    # Given dwie liczby, When dodaję, Then suma
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    # Given dwie liczby, When mnożę, Then iloczyn
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)

    def test_multiply_negative(self):
        self.assertEqual(multiply(-2, 3), -6)


    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
