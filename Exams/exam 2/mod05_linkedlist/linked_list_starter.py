
class LLNode:
    def __init__(self, data, link=None):
        """A linked list node"""
        self.data = data
        self.link = link

    #######################################################
    # All methods below should be implemented recursively #
    #######################################################

    def __len__(self):
        """Returns the length of the linked list"""
        if self.link is None:
            self._len = 1
        else:
            return 1 + len(self.link)

    def __repr__(self):
        """String representation of each node"""
        return '->'.join(self._repr([]))
    
    def _repr(self, item_list):
        """Helper function for __repr__()"""
        item_list.append(f"Node: {self.data}")
        if self.link is not None:
            self.link._repr(item_list)
        return item_list

    def get_tail(self):
        """Returns the tail node of the linked list"""
        if self.link is None:
            return self.data
        else:
            return self.link.get_tail()

    def add_last(self, item):
        """Adds an item to the end of the linked list"""
        if self.link is None:
            self.link = LLNode(item)
        else:
            self.link.add_last(item)

    def sum_all(self):
        """Returns the sum of all the items in the linked list"""
        # One line solution: (I think I can remember this)
        return self.data + (self.link.sum_all() if self.link is not None else 0)
        pass

        # Multi-line solution:
        if self.link is not None:
            sum = self.link.sum_all()
        else: 
            sum = 0
        return self.data + sum

    def contains(self, item):
        """Sees if the linked list contains the item"""
        if self.data == item: return True
        if self.link is None: return False
        return self.link.contains(item)

    def remove_all(self, item):
        """Removes all the nodes with a certain item from the linked list"""
        if self.link is not None:
            self.link = self.link.remove_all(item)
        if self.data == item:
            return self.link
        return self

    def reverse(self):
        """Reverses the items in the linked list"""
        if self.link is None:
            return self
        rev_list = self.link.reverse()
        self.link.link = self
        self.link = None
        return rev_list


#########################################################
# No changes below this point - all your work should be #
# in LLNode.                                            #
#########################################################
class LinkedList:
    def __init__(self, items=None):
        """Initializes a new empty LinkedList"""
        self._head = None
        if items is not None:
            for item in items:
                self.add_last(item)  # use add_last() to maintain ordering

    def add_first(self, item):
        """Adds to beginning of Linked List"""
        self._head = LLNode(item, self._head)

    def remove_first(self):
        """Removes and returns first item"""
        # Edge case
        if self._head is None:
            raise RuntimeError('Cannot remove from an empty list.')
        item = self._head.data  # retrieve data
        self._head = self._head.link  # update head
        return item

    # For demonstration and debug purposes: Prints all the elements
    def __repr__(self):
        """Recursively prints the Linked List"""
        return repr(self._head)

    def __len__(self):
        """Returns the number of nodes in Linked List"""
        return len(self._head) if self._head else 0

    def __contains__(self, item):
        """Returns True if item is in Linked List. Returns False otherwise."""
        if self._head is None:
            return False
        return self._head.contains(item)

    def add_last(self, item):
        """Adds item to end of Linked List"""
        if self._head is None:
            return self.add_first(item)
        self._head.add_last(item)

    def sum_all(self):
        """Returns sum of all items in Linked List"""
        return self._head.sum_all() if self._head else 0

    def remove_all(self, item):
        """Removes all occurrences of item from Linked List"""
        if self._head is not None:
            self._head = self._head.remove_all(item)

    # Reverses the list in linear time, no copying of the data
    def reverse(self):
        """Reverses linked list"""
        # Note that LLNode.reverse() should return the new head
        if self._head is not None:
            self._head = self._head.reverse()

    def get_tail(self):
        """Returns the item stored in tail"""
        return self._head.get_tail() if self._head else None
