import unittest

from converter import UNITS, convert


class ConverterTests(unittest.TestCase):
    def test_distance_conversion(self):
        self.assertAlmostEqual(convert(1, "distance", "mi", "km"), 1.609344)

    def test_weight_conversion(self):
        self.assertAlmostEqual(convert(1, "weight", "kg", "lb"), 2.2046226218)

    def test_us_volume_conversion(self):
        self.assertAlmostEqual(convert(1, "volume", "us_gal", "l"), 3.785411784)

    def test_speed_conversion(self):
        self.assertAlmostEqual(convert(60, "speed", "mph", "km/h"), 96.56064)

    def test_identity_and_negative_values(self):
        self.assertEqual(convert(-4, "distance", "m", "m"), -4)

    def test_invalid_category_units_and_number(self):
        for args in ((1, "temperature", "m", "m"),
                     (1, "distance", "mile", "km"),
                     (float("nan"), "distance", "m", "km"),
                     ("not a number", "distance", "m", "km")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                convert(*args)

    def test_all_categories_have_units(self):
        self.assertEqual(set(UNITS), {"distance", "weight", "volume", "speed"})


if __name__ == "__main__":
    unittest.main()
