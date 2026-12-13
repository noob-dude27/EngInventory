import unittest
from src.dsa.binary_search import binary_search

class test_normal_cases(unittest.TestCase):
    def setUp(self):
        self.data = [1, 9, 10, 30, 40, 150, 200]

    def test_search_at_low(self):
        self.assertEqual(binary_search(self.data, 10), 2)

    def test_search_at_mid(self):
        self.assertEqual(binary_search(self.data, 30), 3)

    def test_search_at_high(self):
        self.assertEqual(binary_search(self.data, 200), 6)

class test_boundary_cases(unittest.TestCase):
    def test_search_single(self):
        data = [1]
        self.assertEqual(binary_search(data, 1), 0)

    def test_search_empty(self):
        data = []
        self.assertEqual(binary_search(data, 0), None)

class test_edge_cases(unittest.TestCase):
    def test_unbounded_search(self):
        data = [1, 9, 10]
        self.assertEqual(binary_search(data, 3), None) # always out of bounds

if __name__ == "__main__":
    unittest.main()