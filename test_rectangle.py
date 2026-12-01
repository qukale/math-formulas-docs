import unittest

import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_area(self):
        res = rectangle.area(3, 4)
        self.assertEqual(res, 12)

    def test_perimeter(self):
        res = rectangle.perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_perimeter_zero(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)


if __name__ == "__main__":
    unittest.main()