# Test by: YSABEL TOBIAS
from src.dsa.avl import AVLTree

import unittest

# ---------- tests ----------
class TestAVLTree(unittest.TestCase):
    def test_empty_tree(self):
        t = AVLTree()
        self.assertEqual(len(t), 0)
        self.assertIsNone(t.min())
        self.assertIsNone(t.max())
        self.assertEqual(t.height(), 0)
        self.assertEqual(t.inorder(), [])
        self.assertFalse(t.delete(5))
        self.assertTrue(t.is_valid())

    def test_insert_and_search(self):
        t = AVLTree()
        for k in [10, 20, 30, 40, 50, 25]:
            self.assertTrue(t.insert(k))
        self.assertEqual(t.inorder(), [10, 20, 25, 30, 40, 50])
        self.assertIn(30, t)
        self.assertNotIn(99, t)
        self.assertEqual(t.min(), 10)
        self.assertEqual(t.max(), 50)
        self.assertTrue(t.is_valid())

    def test_traversals(self):
        t = AVLTree()
        for k in [10, 20, 30, 40, 50, 25]:
            t.insert(k)
        # Expected shape after rotations: root 30, left 20(10,25), right 40(-,50)
        self.assertEqual(t.preorder(), [30, 20, 10, 25, 40, 50])
        self.assertEqual(t.postorder(), [10, 25, 20, 50, 40, 30])
        self.assertEqual(t.level_order(), [30, 20, 40, 10, 25, 50])

    def test_duplicates_ignored(self):
        t = AVLTree()
        self.assertTrue(t.insert(5))
        self.assertFalse(t.insert(5))
        self.assertEqual(len(t), 1)

    def test_rotations(self):
        # Each triple forces a different rotation; root must become 2.
        for keys in ([3, 2, 1], [1, 2, 3], [3, 1, 2], [1, 3, 2]):
            t = AVLTree()
            for k in keys:
                t.insert(k)
            self.assertEqual(t.root.key, 2, keys)
            self.assertEqual(t.height(), 2, keys)
            self.assertTrue(t.is_valid(), keys)

    def test_delete(self):
        t = AVLTree()
        for k in range(1, 11):
            t.insert(k)
        self.assertTrue(t.delete(5))
        self.assertFalse(t.delete(5))
        self.assertNotIn(5, t)
        self.assertEqual(len(t), 9)
        self.assertTrue(t.is_valid())

    def test_delete_all(self):
        t = AVLTree()
        keys = list(range(50))
        for k in keys:
            t.insert(k)
        for k in keys:
            self.assertTrue(t.delete(k))
            self.assertTrue(t.is_valid())
        self.assertEqual(len(t), 0)
        self.assertIsNone(t.root)

    def test_sorted_inserts_stay_balanced(self):
        t = AVLTree()
        for i in range(1, 1025):
            t.insert(i)
        self.assertLessEqual(t.height(), 11)
        self.assertTrue(t.is_valid())

    def test_random_stress(self):
        import random

        nums = random.sample(range(10_000), 2000)
        t = AVLTree()
        for n in nums:
            t.insert(n)
        for n in nums[:1000]:
            t.delete(n)
        self.assertEqual(len(t), 1000)
        self.assertEqual(t.inorder(), sorted(nums[1000:]))
        self.assertTrue(t.is_valid())

if __name__ == "__main__":
    unittest.main()