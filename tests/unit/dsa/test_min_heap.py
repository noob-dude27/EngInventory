from src.dsa.min_heap import min_heap

import unittest

class heap_test_helper(unittest.TestCase):
    def assert_min_heap(self, heap):
        for i in range(len(heap.array)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(heap.array):
                self.assertLessEqual(heap.array[i], heap.array[left])

            if right < len(heap.array):
                self.assertLessEqual(heap.array[i], heap.array[right])

class test_normal_case(heap_test_helper):
    def setUp(self):
        self.mh = min_heap()

    def test_normal_insert(self):
        values = [10, 7, 11, 5, 4, 13]
        for v in values:
            self.mh.insert(v)
        self.assert_min_heap(self.mh)
        self.assertCountEqual(values, self.mh.array)
        self.mh.clear()

    def test_normal_delete(self):
        self.mh.array = [4, 5, 11, 10, 7 ,13]
        self.mh.delete(self.mh.array[4]) # values[4] = 7
        self.assertEqual([4,5,11,10,13], self.mh.array)

    def test_normal_heapify(self):
        values = [10, 7, 11, 5, 4, 13]
        self.mh.array = values
        self.mh.build_heap()
        self.assert_min_heap(self.mh)
        self.assertCountEqual(values, self.mh.array)

    def test_normal_extract_min(self):
        values = [4,5,11,10,7,13]
        self.mh.array = values
        self.assertEqual(values[0], self.mh.extract_min()) # values[0] = 4
        self.assert_min_heap(self.mh)

class test_boundary_case(heap_test_helper):
    def setUp(self):
        self.mh = min_heap()

    def test_mixed_insert(self):
        values = [1000000, 0.001, -500000, 999999.5, -0.5, 250, 0]
        
        for v in values:
            self.mh.insert(v)
        self.assert_min_heap(self.mh)
        self.assertCountEqual(values, self.mh.array)

    def test_empty_insert(self):
        self.mh.insert(None)
        self.assert_min_heap(self.mh)

    def test_duplicate_insert(self):
        values = [1,1,-2,-2,0.5,0.5, 0.001, 0.0001, 3, -3]
        for v in values:
            self.mh.insert(v)
        self.assert_min_heap(self.mh)
        self.assertCountEqual(values, self.mh.array)

    def test_mixed_heapify(self):
        values = [50.5, -10, 30.25, 0, 10.75, -25.5, 5]
        self.mh.array = values
        self.mh.heapify(0, len(values))
        self.mh.build_heap()
        self.assert_min_heap(self.mh)
        self.assertCountEqual(values, self.mh.array)

    def test_empty_heapify(self):
        self.mh.heapify(0, 0)
        self.assert_min_heap(self.mh)

    def test_empty_extract_min(self):
        self.assertEqual(None, self.mh.extract_min())
        self.assert_min_heap(self.mh)

    def test_delete_not_found(self):
        self.mh.array = [4, 5, 11, 10, 7 ,13]
        self.assertFalse(self.mh.delete(8))
        

class test_edge_case(heap_test_helper):
    def setUp(self):
        self.mh = min_heap()

    def test_invalid_insert(self):
        values = [3.14, 1, 9.81, 2.71, None, 6, 4.5]
        with self.assertRaises(TypeError):
            for v in values:
                self.mh.insert(v)
        
    def test_invalid_heapify(self):
        values = [3.14, 1, 9.81, 2.71, None, 6, 4.5]
        self.mh.array = values
        with self.assertRaises(TypeError):
            self.mh.heapify()
            self.mh.build_heap()

    def test_delete_invalid_element(self):
        self.mh.array = [4, 5, 11, 10, 7 ,13]
        self.assertFalse(self.mh.delete("Invalid String"))

if __name__ == "__main__":
    unittest.main()