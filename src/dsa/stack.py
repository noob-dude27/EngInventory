from src.dsa.linked_list import LinkedList

# TODO: ADD COMPLEXITY TABLE  AND DESC

class Stack:
    """
    Is derived from the LinkedList structure.
    Dedicated stack commands are interfaces to the
    LinkedList class itself.
    
    Attributes:
        ll (LinkedList): creates its own LinkedList.
    """
    def __init__(self):
        self.ll = LinkedList()

    @property
    def size(self):
        return self.ll.size

    @property
    def top(self):
        return self.ll.head

    def push(self,data):
        """
        Places the data at the top of the Stack.

        Args:
            data: The data to be stored.
        Returns:
            bool: status of the push.
        """
        self.ll.insert_at_head(data)
        return True

    def pop(self):
        """
        Pops front-most data out of the Stack.
        
        Returns:
            data: The front-most data after it was popped.
        """
        if self.ll.head == None:
            return None
        
        data = self.ll.head.data
        self.ll.remove_at_head()
        return data

    def peek(self):
        """
        Returns the front-most data without popping it.

        Returns:
            data: front-most data
        """
        if self.ll.head == None:
            return None

        return self.ll.head.data

    def traverse(self):
        """
        Is an interface from LinkedList.traverse().
        
        Returns:
            data: the values found in the queue.
        """
        return self.ll.traverse()

    def is_empty(self):
        if self.ll.size == 0:
            return True
        else:
            return False

