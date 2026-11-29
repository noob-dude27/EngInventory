# Test by: EZRA FORTUNADO
# TODO: Improve readability of code

from src.dsa.linked_list import linked_list, node

import unittest

class test_normal_cases(unittest.TestCase):
    def setUp(self):
        self.ll = linked_list()

    def test_insert_at_head(self):
        data = [10,20,30,40]
        for i in data:
            self.ll.insert_at_head(i)

        self.assertEqual(self.ll.traverse(), [40,30,20,10])

    def test_insert_at_tail(self):
        data = [10,20,30,40]
        for i in data:
            self.ll.insert_at_tail(i)
        self.assertEqual(self.ll.traverse(), [10,20,30,40])

    def test_insert_at_pos(self):
        self.ll.insert_at_pos("first", 0)
        self.ll.insert_at_pos("second", 1)
        self.ll.insert_at_pos("third", 2)
        self.assertEqual(self.ll.traverse(),["first", "second", "third"])

    def test_insert_arrangement(self):
        self.ll.insert_at_tail(10)
        self.ll.insert_at_head(20)
        self.ll.insert_at_tail(30)
        self.ll.insert_at_head(40)
        self.assertEqual(self.ll.traverse(), [40,20,10,30])

    def test_traversal(self):
        data = [10,20,30,40]
        for i in data:
            self.ll.insert_at_tail(i)
        self.assertEqual(self.ll.traverse(), [10, 20, 30, 40])
        self.assertEqual(self.ll.traverse(reverse=True), [40, 30, 20, 10])

    def test_remove_node(self):
        self.ll.insert_at_pos("first", 0)
        self.assertTrue(self.ll.remove_node(self.ll.get_at_pos(0)))
        self.assertEqual(self.ll.traverse(), [])

    def test_remove_at_pos(self):
        data = [10,20,30,40,50,60]
        for i in data:
            self.ll.insert_at_tail(i)

        self.assertTrue(self.ll.remove_at_pos(3))
        self.assertEqual(self.ll.traverse(), [10,20,30,50,60])

    def test_remove_at_head(self):
        data = [10,20,30,40]
        for i in data:
            self.ll.insert_at_tail(i)

        self.ll.remove_at_head()
        self.assertEqual(self.ll.traverse(), [20,30,40])
        self.assertEqual(self.ll.head.data, 20)

        self.ll.remove_at_head()
        self.assertEqual(self.ll.traverse(), [30,40])
        self.assertEqual(self.ll.head.data, 30)

    def test_remove_at_tail(self):
        data = [10,20,30,40]
        for i in data:
            self.ll.insert_at_tail(i)

        self.ll.remove_at_tail()
        self.assertEqual(self.ll.traverse(), [10,20,30])
        self.assertEqual(self.ll.tail.data, 30)

        self.ll.remove_at_tail()
        self.assertEqual(self.ll.traverse(), [10,20])
        self.assertEqual(self.ll.tail.data, 20)

    def test_clear(self):
        self.ll.clear()
        self.assertEqual(self.ll.head, None)
        self.assertEqual(self.ll.tail, None)
        self.assertEqual(self.ll.size, 0)
        self.assertEqual(self.ll.traverse(), [])

    def test_update_node(self):
        self.ll.insert_at_head(30)
        self.ll.update_node(self.ll.get_at_pos(0), 40)
        self.assertEqual(self.ll.traverse(), [40])

class test_boundary_cases(unittest.TestCase):
    def setUp(self):
        self.ll = linked_list()
        
    def test_traversal_with_mixed_elements(self):
        data = [10, -30, "Hello world", None, 10.00]
        for d in data:
            self.ll.insert_at_tail(d)

        self.assertEqual(self.ll.traverse(), [10, -30, "Hello world", None, 10.00])
        self.assertEqual(self.ll.traverse(reverse=True), [10.00, None, "Hello world", -30, 10])

    def test_single_node_traversal(self):
        self.ll.insert_at_tail(10)
        self.assertEqual(self.ll.traverse(), [10])
        self.assertEqual(self.ll.traverse(reverse=True), [10])

    def test_insert_mixed(self):
        self.ll.insert_at_tail(10)
        self.ll.insert_at_head(None)
        self.ll.insert_at_head("My string")
        self.ll.insert_at_tail([5,9])
        self.ll.insert_at_pos(0.0001, 4)
        self.assertEqual(self.ll.traverse(), ["My string", None, 10, [5,9], 0.0001])

    def test_single_node_removal(self):
        self.ll.insert_at_tail(10)
        self.ll.remove_node(self.ll.get_at_pos(0))
        self.assertIsNone(self.ll.head, None)
        self.assertIsNone(self.ll.tail, None)
        self.assertEqual(self.ll.size, 0)

    def test_empty_clear(self):
        self.assertEqual(self.ll.head, None)
        self.assertEqual(self.ll.tail, None)
        self.assertEqual(self.ll.size, 0)
        self.assertEqual(self.ll.traverse(), [])

    def test_single_remove_at(self):
        self.ll.insert_at_tail("single")
        self.ll.remove_at_tail()

        self.assertEqual(self.ll.traverse(), [])
        self.assertIsNone(self.ll.head)
        self.assertIsNone(self.ll.tail)

class test_edge_cases(unittest.TestCase):
    def setUp(self):
        self.ll = linked_list()

    def test_empty_traversal(self):
        self.assertEqual(self.ll.traverse(), [])
        self.assertEqual(self.ll.traverse(reverse=True), [])

    def test_pointer_integrity(self):
        # nodes must be [30, 30.00, "30"] through node reference, not just through surface traversal
        data = ["a", "b", "c"]
        for d in data:
            self.ll.insert_at_tail(d)

        nodes = []
        current = self.ll.head

        while current:
            nodes.append(current)
            current = current.next

        for i, node in enumerate(nodes):
            expected_prev = nodes[i - 1] if i > 0 else None
            expected_next = nodes[i + 1] if i < len(nodes) - 1 else None

            self.assertIs(node.prev, expected_prev)
            self.assertIs(node.next, expected_next)

    def test_invalid_update(self):
        self.assertFalse(self.ll.update_node(1,30))

        self.ll.insert_at_tail(20) # at index 0

        self.assertFalse(self.ll.update_node(2,40))

    def test_empty_remove_at(self):
        self.ll.remove_at_tail()
        self.assertEqual(self.ll.traverse(), [])
        self.assertIsNone(self.ll.head)
        self.assertIsNone(self.ll.tail)

if __name__ == "__main__":
    unittest.main()