def area(a, h):
	'''
	Вводим два числа - ширину основания и высоту треугольника к этому оснванию
	Выводим формулу площади треугольника
	'''
	return a*h/2
def perimeter(a,b, c):
	'''
	Вводим длины сторон треугольника
	Выводим сумму длин всех сторон - периметр треугольника
	'''
	return a + b + c

import unittest
class TriangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)
    def test_zero_base(self):
        res = area(0, 10)
        self.assertEqual(res, 0)
    def test_area_float(self):
        res = area(2.5, 3.2)
        self.assertAlmostEqual(res, 4.0)
    def test_perimeter_float(self):
        res = perimeter(2.5, 3.5, 4)
        self.assertAlmostEqual(res, 10.0)
    def test_area_mul(self):
        res = area(3, 4)
        self.assertEqual(res, 6)
    def test_perimeter_mul(self):
        res = perimeter(3, 8, 7)
        self.assertEqual(res, 18)

if __name__ == "__main__":
    unittest.main()
