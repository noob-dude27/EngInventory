class min_heap:
    """
    This heap implementation is made using the python list.
    A min_heap is a binary tree which puts the smallest elements at the root,
    which also means that a parent is always smaller than or equal to its children.

    Attributes:
        array: The array in question must only contain comparable values for
        the min_heap to function.
    """

    def __init__(self):
        self.array = []

    # --- REQUIRED ---
    def insert(self, value):
        """
        Inserts a specified value into the heap.
        NOTE: The value must be a number.

        Args:
            value: The value to be inserted.
        """
        self.array.append(value)
        index = len(self.array) - 1
        
        while index > 0:
            parent = (index - 1) // 2

            if self.array[parent] <= self.array[index]:
                break

            temp = self.array[index]
            self.array[index] = self.array[parent]
            self.array[parent] = temp
            index = parent

    def extract_min(self):
        """
        Extracts the first element of the min_heap, 
        which is the smallest value.

        Returns:
            self.array[0]: The element at index zero, none otherwise.
        """
        if not self.array:
            return None

        smallest = self.array[0]

        self.array[0] = self.array[-1]
        self.array.pop()

        self.heapify(0, len(self.array))

        return smallest

    def heapify(self, index, boundary):
        """
        Enforces the min_heap property within a subtree.
        To rebuild the internal heap array, use build_heap()

        Args:
            index: where to start heaping
            boundary: excludes everything else after that index.
        """
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < boundary and self.array[left] < self.array[smallest]:
            smallest = left
        
        if right < boundary and self.array[right] < self.array[smallest]:
            smallest = right
        
        if smallest != index:
            temp = self.array[index]
            self.array[index] = self.array[smallest]
            self.array[smallest] = temp

            self.heapify(smallest, boundary)

    # --- MISC ---
    def build_heap(self):
        """
        Builds/Rebuilds the internal array into a min_heap.
        """
        size = len(self.array)
        last_non_leaf = size // 2 - 1
        root = -1

        for i in range(last_non_leaf, root, -1):
            self.heapify(i, size)

    def delete(self, value):
        """
        Deletes the value contained within the min_heap

        Args:
            value: The value to be deleted
        Returns:
            bool: True if operation was successful, False otherwise.
        """
        # Find the value
        for index in range(len(self.array)):
            if self.array[index] == value:
                break
        else:
            return False

        # Replace the deleted element with the last element
        self.array[index] = self.array[-1]
        self.array.pop()

        if index >= len(self.array):
            return True

        # Determine whether to sift up or sift down
        if index > 0:
            parent = (index - 1) // 2

            if self.array[index] < self.array[parent]:
                # Sift up
                while index > 0:
                    parent = (index - 1) // 2

                    if self.array[parent] <= self.array[index]:
                        break

                    self.array[index], self.array[parent] = (
                        self.array[parent], self.array[index]
                    )

                    index = parent
                return True

        # Sift down
        self.heapify(index, len(self.array))
        return True

    def clear(self):
        """
        Clears the entire heap of elements.
        """
        self.array.clear()