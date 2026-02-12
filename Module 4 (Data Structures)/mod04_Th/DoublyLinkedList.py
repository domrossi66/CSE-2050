class Node:
    def __init__(self, data, prev=None, link=None):
        self.data = data
        self.prev = prev
        self.link = link

        if prev is not None:
            prev.link = self

        elif link is not None:
            link.prev = self

class DoublyLinkedList:
    def __init__(self, items=None):
        self._head = None
        self._tail = None
        self._len = 0

        if items is not None:
            for item in items:
                self.add_last(item)

    def get_head(self):
        if self._head is not None:
            return self._head.data

    def get_tail(self):
        if self._tail is not None:
            return self._tail.data

    def add_last(self, item):
    

        new_node = Node(item, prev=self._tail, link=None)
        
        if self._tail is None:
            self._head = new_node
        else:
            self._tail.link = new_node
        
        self._tail = new_node

        self._len += 1

    def __len__(self): return self._len

        