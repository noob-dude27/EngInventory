# Test by: EZRA FORTUNADO
# TODO: Improve readability of code, learn how to write better tests cuz this sucks

from src.dsa.hash_table import HashTable
from src.dsa.linked_list import LinkedList

import unittest

class TestNormalCases(unittest.TestCase):
    def setUp(self):
        self.ht = HashTable()

    def test_init_default(self):
        new_ht = HashTable()
        self.assertTrue(type(new_ht.buckets[0]), type(LinkedList()))
        self.assertEqual(new_ht.buckets[0].size, 0)

    def test_init_custom(self):
        new_ht = HashTable(10, 1)
        for i in range(10):
            self.assertTrue(type(new_ht.buckets[i]), type(LinkedList()))
            self.assertEqual(new_ht.buckets[i].size, 0)

    def test_insert_single(self):
        self.assertTrue(self.ht.insert("Hello", "World"))
        self.assertEqual(self.ht.retrieve("Hello"), "World")

    def test_insert_multiple(self):
        self.assertTrue(self.ht.insert("Hello", "World")) # Hello -> World
        self.assertTrue(self.ht.insert("Goodbye", "Now")) # Goodbye -> Now
        self.assertTrue(self.ht.insert("Computer", "Engineering")) # Computer -> Engineering
        
        self.assertEqual(self.ht.retrieve("Hello"), "World")
        self.assertEqual(self.ht.retrieve("Goodbye"), "Now")
        self.assertEqual(self.ht.retrieve("Computer"), "Engineering")

    def test_element_count(self):
        self.ht.insert("A", 1)
        self.ht.insert("B", 2)
        self.assertEqual(self.ht.element_count, 2)

        self.ht.remove("A")
        self.assertEqual(self.ht.element_count, 1)

    def test_retrieval(self):
        self.assertTrue(self.ht.insert("Hello", "World"))
        self.assertEqual(self.ht.retrieve("Hello"), "World")

    def test_remove_existing(self):
        self.assertTrue(self.ht.insert("Hello", "World"))
        self.assertTrue(self.ht.insert("Goodness", "Gracious"))

        self.assertTrue(self.ht.remove("Hello"))
        self.assertTrue(self.ht.remove("Goodness"))

    def test_update(self):
        self.ht.insert("good", "day")
        self.ht.update("good", "night")
        self.assertEqual(self.ht.retrieve("good"), "night")


class TestBoundaryCases(unittest.TestCase):
    def setUp(self):
        ht_size = 1
        load_factor = 1000 # I set this to an impossible value to force collision
        self.ht = HashTable(ht_size, load_factor)

    def test_init_size_zero(self):
        with self.assertRaises(ValueError):
            HashTable(0)
        
    def test_insert_collision(self):
        self.ht.insert("Hello", "World")
        self.ht.insert("Hey", "There")
        self.assertEqual(self.ht.peek(0), [["Hello", "World"], ["Hey", "There"]])

    def test_retrieve_at_empty(self):
        self.assertFalse(self.ht.retrieve("Hello"))

    def test_retrieve_collision(self):
        self.ht.insert("Hello", "World")
        self.ht.insert("Hey", "There")

        self.assertEqual(self.ht.retrieve("Hello"), "World")
        self.assertEqual(self.ht.retrieve("Hey"), "There")

    def test_remove_collision(self):
        self.ht.insert("Hello", "World")
        self.ht.insert("Hey", "There")

        self.assertTrue(self.ht.remove("Hello"))
        self.assertEqual(self.ht.retrieve("Hey"), "There")
            
        
class TestEdgeCases(unittest.TestCase):
    def setUp(self):
        self.ht = HashTable()

    def test_insert_duplicate(self):
        self.assertTrue(self.ht.insert("Hello", "World"))
        self.assertFalse(self.ht.insert("Hello", "World"))

    def test_remove_non_existent_key(self):
        self.assertFalse(self.ht.remove("Hello"))

    def test_remove_same_key_twice(self):
        self.ht.insert("Something","New")
        self.assertTrue(self.ht.remove("Something"))
        self.assertFalse(self.ht.remove("Something"))

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            HashTable(-10)

    def test_invalid_key(self):
        ht = HashTable()
        with self.assertRaises(TypeError):
            ht.insert(None, "value")

if __name__ == "__main__":
    unittest.main()