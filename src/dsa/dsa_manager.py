# Sort by alphabet later
from src.dsa.dsa_sort import quicksort
from src.dsa.hash_table import hash_table
from src.dsa.linked_list import linked_list
from src.dsa.min_heap import min_heap
from src.dsa.queue import queue
from src.dsa.stack import stack
from src.dsa.binary_search import binary_search

class dsa_manager:
    def __init__(self):
        self.hash_table = hash_table()
        self.linked_list = linked_list()
        self.min_heap = min_heap()
        self.avl_tree = None
        self.trie = None
        self.queue = queue()
        self.stack = stack()
        self.binary_search = binary_search
        self.quicksort = quicksort

    def populate_hash_table(self, items):
        for item in items:
            self.hash_table.insert(
                str(item[0]), item
            )

if __name__ == "__main__":
    pass