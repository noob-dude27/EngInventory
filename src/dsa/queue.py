# Temp fix as I fix import problems
# TODO: ADD COMPLEXITY TABLE  AND DESC

from src.dsa.linked_list import LinkedList

class Queue:
    """
    Is derived from the LinkedList structure.
    Dedicated Queue commands are interfaces to the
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

    def enqueue(self,data):
        """
        Places the data at the end of the Queue.

        Args:
            data: The data to be stored.
        Returns:
            bool: True if successful, False otherwise.
        """
        if self.ll.insert_at_tail(data):
            return True
        else:
            return False

    def dequeue(self):
        """
        Pops front-most data out of the Queue.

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
            data: front-most data.
        """
        if self.ll.head == None:
            return None

        return self.ll.head.data

    def traverse(self, reverse=False):
        """
        Is an interface to LinkedList.traverse().

        Returns:
            data: the elements found in the Queue.
        """
        return self.ll.traverse(reverse)

    def is_empty(self):
        if self.ll.size == 0:
            return True
        else:
            return False
