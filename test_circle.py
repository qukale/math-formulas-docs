import math
import unittest

import circle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        res = circle.area(1)
        self.assertAlmostEqual(res, math.pi)

    def test_area_doc_example(self):
        res = circle.area(2)
        self.assertAlmostEqual(res, 12.566370614359172)

    def test_area_zero(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = circle.perimeter(1)
        self.assertAlmostEqual(res, 2 * math.pi)

    def test_perimeter_zero(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)


if __name__ == "__main__":
    unittest.main()