# Test by: YSABEL TOBIAS
from src.dsa.d3 import Trie

import unittest


class test_normal_cases(unittest.TestCase):

    def setUp(self):
        self.trie = Trie(["car", "cart", "cat", "dog", "do", "dot"])

    def test_insert_and_search(self):
        self.assertTrue(self.trie.insert("apple"))
        self.assertTrue(self.trie.search("apple"))
        self.assertFalse(self.trie.search("banana"))

    def test_starts_with(self):
        self.assertTrue(self.trie.starts_with("ca"))
        self.assertTrue(self.trie.starts_with("car"))
        self.assertFalse(self.trie.starts_with("ce"))

    def test_autocomplete(self):
        self.assertEqual(
            self.trie.autocomplete("ca"),
            ["car", "cart", "cat"]
        )

    def test_delete(self):
        self.assertTrue(self.trie.delete("cart"))
        self.assertFalse(self.trie.search("cart"))
        self.assertTrue(self.trie.search("car"))

    def test_length(self):
        self.assertEqual(len(self.trie), 6)

        self.trie.insert("apple")
        self.assertEqual(len(self.trie), 7)

        self.trie.delete("dog")
        self.assertEqual(len(self.trie), 6)


class test_boundary_cases(unittest.TestCase):

    def test_empty_trie(self):
        trie = Trie()

        self.assertEqual(len(trie), 0)
        self.assertFalse(trie.search("apple"))
        self.assertFalse(trie.starts_with("a"))
        self.assertEqual(trie.autocomplete(), [])
        self.assertFalse(trie.delete("apple"))

    def test_single_word(self):
        trie = Trie(["apple"])

        self.assertEqual(len(trie), 1)
        self.assertTrue(trie.search("apple"))
        self.assertEqual(trie.autocomplete(), ["apple"])

        self.assertTrue(trie.delete("apple"))
        self.assertEqual(len(trie), 0)


class test_edge_cases(unittest.TestCase):

    def setUp(self):
        self.trie = Trie(["car", "cart"])

    def test_duplicate_insertion(self):
        self.assertFalse(self.trie.insert("car"))
        self.assertEqual(len(self.trie), 2)

    def test_invalid_insertion(self):
        invalid_inputs = ["", None, 123, [], {}]

        for word in invalid_inputs:
            with self.subTest(word=word):
                with self.assertRaises(ValueError):
                    self.trie.insert(word)

    def test_shared_prefix_deletion(self):
        # Deleting a shorter word must preserve its longer word.
        self.assertTrue(self.trie.delete("car"))
        self.assertFalse(self.trie.search("car"))
        self.assertTrue(self.trie.search("cart"))

        # Deleting the longer word must not affect other words.
        self.assertTrue(self.trie.insert("car"))
        self.assertTrue(self.trie.delete("cart"))
        self.assertTrue(self.trie.search("car"))

    def test_delete_nonexistent_word(self):
        self.assertFalse(self.trie.delete("cat"))
        self.assertFalse(self.trie.delete("ca"))
        self.assertEqual(len(self.trie), 2)

    def test_to_dict(self):
        result = self.trie.to_dict()

        self.assertEqual(result["name"], "")
        self.assertEqual(
            [child["name"] for child in result["children"]],
            ["c"]
        )

        c_node = result["children"][0]
        a_node = c_node["children"][0]

        self.assertEqual(
            [child["name"] for child in a_node["children"]],
            ["r"]
        )

if __name__ == "__main__":
    unittest.main()