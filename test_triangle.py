import unittest

import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        res = triangle.area(6, 4)
        self.assertEqual(res, 12)

    def test_area_odd(self):
        res = triangle.area(3, 3)
        self.assertEqual(res, 4.5)

    def test_area_zero_height(self):
        res = triangle.area(5, 0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_zero(self):
        res = triangle.perimeter(0, 0, 0)
        self.assertEqual(res, 0)


if __name__ == "__main__":
    unittest.main()