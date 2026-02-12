class Node:
    def __init__(self, item, link = None):
        """Initializes a node"""
        self.item = item
        self.link = link

    def __repr__(self):
        """Returns a string representation of a node"""
        return f"Node({self.item})"
    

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
        if self._head is None:
            return None
        return self._head.item
    
    def get_tail(self):
        """Returns the tail node"""
        if self._tail is None:
            return None
        return self._tail.item
    
    def add_last(self, item):
        """Adds a node to the end of the linked list"""
        if self._head is None:
            self._head = self._tail = Node(item)        #if there's no node, it creates a node that is both the head and the tail
        else:
            node = Node(item)                           #creates a new node
            self._tail.link = node                      #the link of the previous tail now points to the new node
            self._tail = self._tail.link                #the new node becomes the tail
        self._len += 1                                  #increases the length

    def add_first(self, item):
        """"Adds a node to the beginning of the linked list"""
        node = Node(item) 
        if self._head is None:
            self._head = self._tail = node              #same case as add_last if there's no nodes
        else:                          
            self._head.link = node                      #the head link points to the new node
            self._head = self._head.link                #the prevoius head becomes the link of the one we just added
        self._len += 1                                  #increases the length

    def remove_first(self):
        """Removes the head of the linked list"""
        if self._head is None:
            raise RuntimeError("Nothing to remove")
        item = self._head.item  # Access the correct attribute 'item'
        self._head = self._head.link
        if self._head is None:
            self._tail = None
        self._len -= 1
        return item


    def remove_last(self):
        """Removes the tail of the linked list"""
        if self._head is self._tail:
            return self.remove_first()
        else:
            currentnode = self._head
        while currentnode.link is not self._tail:
            currentnode = currentnode.link
        item = self._tail.item
        self._tail = currentnode
        self._len -= 1
        return item

if __name__ == "__main__":
    L = LinkedList()
    L.add_first(1)
    L.add_last(2)
    L.add_first(3)
    L.add_first(4)
    L.add_last(5)
    
    for i in range(3):
        print(L._head.link.item)