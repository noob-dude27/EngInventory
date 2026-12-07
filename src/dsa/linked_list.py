# Module by: EZRA FORTUNADO
#   core operations have now been added

# TODO: ADD COMPLEXITY TABLE  AND DESC

class node:
    """
    Represents a single node in a doubly linked list.

    Attributes:
        data: The value stored in the node.
        prev: Reference to the previous node.
        next: Reference to the next node.
    """
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class linked_list:
    """
    Implements a doubly linked list.

    Attributes:
        head: Reference to the first node.
        tail: Reference to the last node.
        size: Number of nodes currently in the list.
    """
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # SEARCH
        # This is a hash_table dependency
    def find(self, data, data_index=None): 
        """
        Searches the linked list for the first node containing the matching value.

        Args:
            data: The value to search for.
            data_index: Assuming the data is iterable, finds the value at such index.

        Returns:
            node: The first node containing the specified value.
                If no matching node exists, returns None.
        """
        current = self.head

        while current is not None:
            target = current.data

            if data_index is not None:
                target = target[data_index]

            if target == data:
                return current

            current = current.next

        return None

    # ACCESS
    def get_at_pos(self, position):
        """
        Retrieves the node at the specified position.

        Args:
            pos: The index of the node to retrieve.

        Returns:
            node: returns the node at that position
        """
        if not isinstance(position, int) or isinstance(position, bool):
            return None
        
        if position < 0 or position >= self.size:
            return None

        current = self.head

        for _ in range(position):
            if current is None:
                return None

            current = current.next

        return current

    # TRAVERSAL
    def traverse(self, reverse=False):
        """
        Retrieves the values stored in the linked list.

        Args:
            reverse (bool): If True, traverses from tail to head.
            Defaults to False, which traverses from head to tail.

        Returns:
            list: A list containing the values in traversal order.
        """
        if reverse:
            current = self.tail
        else:
            current = self.head
        
        result = []

        while current != None:
            result.append(current.data)

            if reverse:
                current = current.prev
            else:
                current = current.next

        return result    
    
    # INSERTION
    def insert_at_tail(self, data):
        """
        Inserts a node at the end of the linked list.

        Args:
            data: The value to store in the new node.

        Returns:
            node: The newly created node.
        """
        new = node(data)

        if self.head == None:
            self.head = new
            self.tail = new
        else:
            self.tail.next = new
            new.prev = self.tail
            self.tail = new

        self.size += 1

        return new

    def insert_at_head(self, data):
        """
        Inserts a node at the beginning of the linked list.

        Args:
            data: The value to store in the new node.

        Returns:
            node: The newly created node.
        """
        new = node(data)

        if self.head == None:
            self.head = new
            self.tail = new
        else:
            new.next = self.head
            self.head.prev = new
            self.head = new

        self.size += 1

        return new

    def insert_at_pos(self, data, position):
        """
        Inserts a new node at the specified position relative 
        to the head. It pushes the current node occupying that spot 
        tailwards.

        Args:
            pos: The index at which to insert the new node.
            data: The value to store in the new node.

        Returns:
            bool: If the operations succeeds returns True, false otherwise
        """
        if not isinstance(position, int) or isinstance(position, bool):
            return False

        if position < 0 or position > self.size:
            return False

        if position == 0:
            return self.insert_at_head(data)

        if position == self.size:
            return self.insert_at_tail(data)

        new = node(data)
        old = self.get_at_pos(position - 1)

        new.next = old.next
        new.prev = old

        old.next.prev = new
        old.next = new

        self.size += 1

        return True
  
    # REMOVAL
    def remove_at_head(self):
        """
        Removes the first node of the linked list.

        Returns:
            bool: True if a node was removed, False otherwise.
        """
        if self.head != None:
            old_head = self.head
            self.head = self.head.next

            if self.head != None:
                self.head.prev = None
            else:
                self.tail = None

            old_head.next = None
            self.size -= 1
            return True
        else:
            return False
        
    def remove_at_tail(self):
        """
        Removes the first node of the linked list.
        
        Returns:
            bool: True if a node was removed, False otherwise.
        """
        if self.tail != None:
            old_tail = self.tail
            self.tail = self.tail.prev

            if self.tail != None:
                self.tail.next = None
            else:
                self.head = None

            old_tail.next = None
            old_tail.prev = None
            self.size -= 1
            return True
        else:
            return False

    def remove_at_pos(self, position):
        """
        Removes a node at a specified position.

        Returns:
            bool: True if a node was removed, False otherwise.
        """
        # implement as needed
        if not isinstance(position, int) or isinstance(position, bool):
            return False

        if position < 0 or position >= self.size:
            return False

        node = self.get_at_pos(position)
        node.next.prev = node.prev
        node.prev.next = node.next
        node = None

        self.size -= 1

        return True

    def remove_node(self, node):
        """
        Removes the supplied node from the linked_list itself

        Args:
            data: The value to search for and remove.

        Returns:
            bool: True if a node was removed, False otherwise.
        """
        if node == None:
            return False

        if node.prev != None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next != None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None

        self.size -= 1
        return True

    # MODIFICATION
    def update_node(self, node_, new_data):
        """
        Overwrites the node's data with new_data.

        Args:
            node_: A linked_list node
            new_data: The new data to be applied
        Returns:
            bool: Returns true if success, false otherwise.
        """

        if not isinstance(node_ ,node):
            return False
            
        node_.data = new_data
        return True

    # CLEAR
    def clear(self):
        """
        Removes all nodes from the linked list and resets size count.
        """
        self.head = None
        self.tail = None
        self.size = 0
    
