# MODULE BY: YSABEL TOBIAS
"""Trie (prefix tree) implementation.

Run:  python trie.py
"""

class Node:
    def __init__(self):
        self.children = {}
        self.is_word = False
        self.item_ids = []


class Trie:
    def __init__(self, words=()):
        self.root = Node()
        self._size = 0
        for word in words:
            self.insert(word)

    def __len__(self):
        return self._size

    def __contains__(self, word):
        return self.search(word)

    def insert(self, word, item_id):
        """Add a word. Returns False if it was already stored."""
        if not isinstance(word, str) or not word:
            raise ValueError("word must be a non-empty string")

        node = self.root

        for char in word:
            node = node.children.setdefault(char, Node())

        if item_id in node.item_ids:
            return False

        node.item_ids.append(item_id)
        node.is_word = True
        self._size += 1

        return True

    def _find(self, prefix):
        node = self.root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix):
        node = self._find(prefix)
        return node is not None and (node.is_word or bool(node.children))

    def autocomplete(self, prefix=""):
        """Return all words beginning with prefix, in sorted order."""
        start = self._find(prefix)

        if start is None:
            return []

        words, stack = [], [(start, prefix)] # uses a stack??

        while stack:
            node, text = stack.pop()

            if node.is_word:
                words.append((text, node.item_ids))

            for char in sorted(node.children, reverse=True):
                stack.append((node.children[char], text + char))

        return words

    def delete(self, word):
        """Remove a word and prune unused nodes. Returns False if absent."""
        node, path = self.root, []
        for char in word:
            if char not in node.children:
                return False
            path.append((node, char))
            node = node.children[char]
        if not node.is_word:
            return False
        node.is_word = False
        self._size -= 1
        for parent, char in reversed(path):
            child = parent.children[char]
            if child.is_word or child.children:
                break
            del parent.children[char]
        return True

    def to_dict(self):
        """Nested dict in the shape d3.hierarchy() expects."""
        def convert(node, char):
            return {
                "name": char,
                "isWord": node.is_word,
                "children": [convert(node.children[c], c)
                             for c in sorted(node.children)],
            }
        return convert(self.root, "")


if __name__ == "__main__":
    demo = Trie(["car", "cart", "cat", "dog", "do", "dot", "tea", "ten"])
    print(demo.autocomplete("ca"))
