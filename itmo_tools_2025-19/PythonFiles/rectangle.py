def area(a, b):
    '''
    Принемает на вход два числа
    Возвращет их произведение
    '''	     
    return a * b 

def perimeter(a, b):
    '''
    Принемает на вход два числа
    Возвращет их сумму умноженную на 2
    ''' 
    return (a + b)*2

import unittest

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)
    def test_area_mul(self):
        res = area(3, 4)
        self.assertEqual(res, 12)
    def test_perimeter_mul(self):
        res = perimeter(3, 8)
        self.assertEqual(res, 22)

if __name__ == "__main__":
    unittest.main()


