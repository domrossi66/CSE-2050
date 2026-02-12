from linkedlist import Node, LinkedList # get linkedlist.py from lab
 
class ReversableLinkedList(LinkedList):

    def reverse(self):
        """Reverses a linked list"""
        if self._head is None or self._tail is None:        #disallows user to reverse empty linked list
            raise RuntimeError("No list to reverse")
        previous = None
        current =self._head
        while current:                                      #while there are nodes to go through:
            next = current.link                             #tracks the next node
            current.link = previous                         #current node now links to previous node    
            previous = current                              #moves previous forward
            current = next                                  #moves current forward
        self._head, self._tail  = self._tail, self._head    #switches the head and tails



class SortedLinkedList(LinkedList):

    def __init__(self, items = None):
        """Initializes a node"""
        super().__init__()
        if items is not None:
            for i in items:
                self.add_sorted(i)

    def add_first(self, item):
        """Overloads the add_first() method from LinkedList"""
        raise NotImplementedError(f"Use add_sorted({item}) instead")
    
    def add_last(self, item):
        """Overloads the add_last() method from LinkedList"""
        raise NotImplementedError(f"Use add_sorted({item}) instead")

    def add_sorted(self, item):
        """Inserts a node just before the first one with an item of a greater value"""
        n1 = Node(item)

        if not self._head:                  #add to empty list by making new node head and tail
            n1.link = self._head
            self._head = n1
            self._tail = n1
            self._len += 1 
            return 
        if item <= self._head.item:         #add when item < head
            n1.link = self._head            #links to the head
            self._head = n1                 #new head is what we just added
            self._len += 1                  #update length
            return
        
        current = self._head
        while current.link and current.link.item < item:
            current = current.link          #traverses list
        n1.link = current.link              #new node inserted before current node
        current.link = n1
        if not n1.link:                     #update tail
            self._tail = n1
        self._len += 1                      #update length

class UniqueLinkedList(LinkedList):

    def remove_dups(self):
        """Removes any duplicate nodes in a linked list"""

        track_dict = {}                             #dictionary that keeps track of the nodes copy nodes
        previous = None
        current = self._head
        while current:
            if current.item in track_dict:          #if there is a duplicate:
                track_dict[current.item] += 1       #dictionary adds an occurence
                previous.link = current.link        #the previous node now links to the next node, "removing" the duplicate
                self._len -= 1                      #decrease the length one
            else:
                track_dict[current.item] = 0        #adds the item to track_dict if it hasn't been already
                previous = current                  #iterates to next node
            current = current.link
        return track_dict
                 

if __name__ == "__main__":
    pass