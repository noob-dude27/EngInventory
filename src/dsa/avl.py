# MODULE BY: YSABEL TOBIAS
"""AVL Tree (self-balancing binary search tree) in Python.

Supports: insert, delete, search, min/max, traversals, height, validation,
and a sideways pretty-print. All core operations run in O(log n).

Usage:
    python avl_tree.py          # run the demo
    python avl_tree.py --test   # run the built-in unit tests
"""

import unittest


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # a new node is a leaf


class AVLTree:
    def __init__(self):
        self.root = None
        self._size = 0

    # ---------- helpers ----------
    @staticmethod
    def _height(node):
        return node.height if node else 0

    def _balance_factor(self, node):
        return self._height(node.left) - self._height(node.right) if node else 0

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    # ---------- rotations ----------
    def _rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        self._update_height(node)
        bf = self._balance_factor(node)

        # Left heavy
        if bf > 1:
            if self._balance_factor(node.left) < 0:  # Left-Right case
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)  # Left-Left case

        # Right heavy
        if bf < -1:
            if self._balance_factor(node.right) > 0:  # Right-Left case
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)  # Right-Right case

        return node

    # ---------- insert ----------
    def insert(self, key):
        """Insert key. Duplicates are ignored. Returns True if inserted."""
        before = self._size
        self.root = self._insert(self.root, key)
        return self._size > before

    def _insert(self, node, key):
        if node is None:
            self._size += 1
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  # duplicate
        return self._rebalance(node)

    # ---------- delete ----------
    def delete(self, key):
        """Delete key. Returns True if it was present."""
        before = self._size
        self.root = self._delete(self.root, key)
        return self._size < before

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None or node.right is None:
                self._size -= 1
                return node.left or node.right
            # Two children: replace with in-order successor
            succ = self._min_node(node.right)
            node.key = succ.key
            node.right = self._delete(node.right, succ.key)
        return self._rebalance(node)

    # ---------- queries ----------
    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def __contains__(self, key):
        return self.search(key)

    def __len__(self):
        return self._size

    @staticmethod
    def _min_node(node):
        while node.left:
            node = node.left
        return node

    def min(self):
        return self._min_node(self.root).key if self.root else None

    def max(self):
        node = self.root
        if not node:
            return None
        while node.right:
            node = node.right
        return node.key

    def height(self):
        return self._height(self.root)

    # ---------- traversals ----------
    def inorder(self):
        out = []

        def go(n):
            if n:
                go(n.left)
                out.append(n.key)
                go(n.right)

        go(self.root)
        return out

    def preorder(self):
        out = []

        def go(n):
            if n:
                out.append(n.key)
                go(n.left)
                go(n.right)

        go(self.root)
        return out

    def postorder(self):
        out = []

        def go(n):
            if n:
                go(n.left)
                go(n.right)
                out.append(n.key)

        go(self.root)
        return out

    def level_order(self):
        from collections import deque

        out, q = [], deque([self.root] if self.root else [])
        while q:
            n = q.popleft()
            out.append(n.key)
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
        return out

    # ---------- validation / display ----------
    def is_valid(self):
        """Check BST ordering, correct heights, and AVL balance everywhere."""

        def check(n, lo, hi):
            if n is None:
                return True, 0
            if (lo is not None and n.key <= lo) or (hi is not None and n.key >= hi):
                return False, 0
            lok, lh = check(n.left, lo, n.key)
            rok, rh = check(n.right, n.key, hi)
            h = 1 + max(lh, rh)
            ok = lok and rok and abs(lh - rh) <= 1 and n.height == h
            return ok, h

        return check(self.root, None, None)[0]

    def __str__(self):
        """Sideways view: root on the left, right subtree on top."""
        lines = []

        def go(n, depth):
            if n:
                go(n.right, depth + 1)
                lines.append("    " * depth + f"{n.key} (h={n.height})")
                go(n.left, depth + 1)

        go(self.root, 0)
        return "\n".join(lines) if lines else "(empty)"