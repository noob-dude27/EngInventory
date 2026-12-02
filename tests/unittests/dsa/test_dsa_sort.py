import unittest
from src.dsa.dsa_sort import dsa_sort

class test_normal_cases(unittest.TestCase):
    def test_normal_data(self):
        data = [-4,3,9,2,-1,8,6,-7]
        dsa_sort(data) 
        self.assertEqual([-7,-4,-1,2,3,6,8,9], data)

    def test_float_data(self):
        data = [1.01, 1.02, 1, 0.75, -0.39, 3]
        dsa_sort(data)
        self.assertEqual([-0.39, 0.75, 1, 1.01, 1.02, 3],data)

    
class test_boundary_cases(unittest.TestCase):
    def test_duplicate_elements(self):
        data = [5,3,5,4,3,9,0,-1,-1]
        dsa_sort(data)
        self.assertEqual([-1,-1,0,3,3,4,5,5,9], data)

    def test_float_precision(self):
        data = [0.99, 0.999, 0.99999, 0.9, 1]
        dsa_sort(data)
        self.assertEqual([0.9, 0.99, 0.999, 0.99999, 1], data)


class test_edge_cases(unittest.TestCase):
    def test_invalid_elements(self):
        data = [False, None, True, 4, 8, -3.54]
        with self.assertRaises(TypeError):
            dsa_sort(data)


if __name__ == "__main__":
    unittest.main()