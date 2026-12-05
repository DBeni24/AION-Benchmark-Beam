import unittest
from decimal import Decimal
from pricing import quote


class TestQuote(unittest.TestCase):
    def test_basic_no_cached(self):
        self.assertEqual(quote(1000, 500), Decimal("0.09"))

    def test_cached_portion(self):
        self.assertEqual(quote(1000, 500, 200), Decimal("0.08412"))

    def test_all_cached(self):
        self.assertEqual(quote(1000, 0, 1000), Decimal("0.0006"))

    def test_zero_tokens(self):
        self.assertEqual(quote(0, 0, 0), Decimal("0"))

    def test_output_only(self):
        self.assertEqual(quote(0, 10, 0), Decimal("0.0012"))

    def test_cached_equals_input(self):
        self.assertEqual(quote(5, 0, 5), Decimal("0.000003"))

    def test_large_values(self):
        result = quote(1_000_000, 500_000, 200_000)
        expected = 800_000 * Decimal("0.00003") + 200_000 * Decimal("0.0000006") + 500_000 * Decimal("0.00012")
        self.assertEqual(result, expected)

    def test_return_type_decimal(self):
        self.assertIsInstance(quote(10, 5, 2), Decimal)
        self.assertIs(type(quote(10, 5, 2)), Decimal)

    def test_no_rounding(self):
        self.assertEqual(quote(1, 1, 0), Decimal("0.00015"))

    def test_keyword_cached(self):
        self.assertEqual(quote(input_tokens=10, output_tokens=5, cached_tokens=2),
                         quote(10, 5, 2))

    def test_cached_default_zero(self):
        self.assertEqual(quote(10, 5), quote(10, 5, 0))

    def test_negative_input(self):
        with self.assertRaises(ValueError):
            quote(-1, 0, 0)

    def test_negative_output(self):
        with self.assertRaises(ValueError):
            quote(0, -1, 0)

    def test_negative_cached(self):
        with self.assertRaises(ValueError):
            quote(0, 0, -1)

    def test_cached_exceeds_input(self):
        with self.assertRaises(ValueError):
            quote(5, 0, 6)

    def test_bool_input(self):
        with self.assertRaises(ValueError):
            quote(True, 0, 0)

    def test_bool_output(self):
        with self.assertRaises(ValueError):
            quote(0, True, 0)

    def test_bool_cached(self):
        with self.assertRaises(ValueError):
            quote(0, 0, True)

    def test_float_input(self):
        with self.assertRaises(ValueError):
            quote(1.0, 0, 0)

    def test_str_input(self):
        with self.assertRaises(ValueError):
            quote("1", 0, 0)

    def test_none_input(self):
        with self.assertRaises(ValueError):
            quote(None, 0, 0)

    def test_float_cached(self):
        with self.assertRaises(ValueError):
            quote(5, 0, 1.0)

    def test_cached_greater_equal_boundary(self):
        self.assertEqual(quote(3, 0, 3), Decimal("0.0000018"))
        with self.assertRaises(ValueError):
            quote(3, 0, 4)


if __name__ == "__main__":
    unittest.main()
