class Node:
    def __init__(self, data, link = None):
        """Initializes a node"""
        self.data = data
        self.link = link

    def __repr__(self):
        """Returns a string representation of a node"""
        return f"Node({self.data}) --> {self.link}"

class LinkedList:
    def __init__(self, items = None):
        """Initializes a linked list"""
        self._head = None
        self._len = 0
        self._tail = None
        if items is not None:
            for i in items:
                self.add_last(i)

    
    def __len__(self):
        """Returns length of linked list"""
        return self._len
    
    def get_head(self):
        """Returns the head node"""
        if self._head is not None:
            return self._head.data
        return None
    
    def get_tail(self):
        """Returns the tail node"""
        if self._tail is not None:
            return self._tail.data
        return None

    def add_first(self, data):
        """Adds a node to beginning of linked list"""
        new_node = Node(data, self._head)
        self._head = new_node
        if self._tail is None:
            self._tail = new_node
        self._len += 1

    def remove_first(self):
        """Removes the head of the linked list"""
        if self._head is None:
            raise RuntimeError("LinkedList is empty")
        item = self._head.data
        self._head = self._head.link
        if self._head is None:
            self._tail = None
        self._len -= 1
        return item
    
    def add_last(self, data):
        """Adds a node to the end of linked list"""
        if self._head is None:
            self.add_first(data)
        new_node = Node(data)
        self._tail.link = new_node
        self.tail = new_node
        self._len += 1

    def remove_last(self):
        """Removes the last item in the linked list"""
        if self._head is None:
            raise RuntimeError("LinkedList is empty")
        if self._head.link is None:
            return self.remove_first()
        current_node = self._head
        while current_node.link.link is not None:
            current_node = current_node.link
        item = current_node.link.data
        current_node.link = None
        self._tail = current_node
        self._len -= 1
        return item