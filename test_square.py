import unittest

import square


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        res = square.area(3)
        self.assertEqual(res, 9)

    def test_area_zero(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_area_float(self):
        res = square.area(1.5)
        self.assertAlmostEqual(res, 2.25)

    def test_perimeter(self):
        res = square.perimeter(3)
        self.assertEqual(res, 12)

    def test_perimeter_zero(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)


if __name__ == "__main__":
    unittest.main()