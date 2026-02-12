class ListQueue:
    def __init__(self):
        self._L = []

    def enqueue(self, item):    #O(1)
        self._L.append(item)    #adds item to end of the line

    def dequeue(self):          #O(n)  
        return self._L.pop(0)   #removes first item in line

    def peek(self):             #O(1)
        return self._L[0]       #see who's first in line

    def __len__(self):          #O(1)
        return len(self._L)     #returns length
    
    def is_empty(self):         #O(1)
        return len(self) == 0   #returns true if the length is 0
    
    #one operation in this will always be linear
    #we can make a "head", and shift it over to view the first item instead of removing it entirely

    def dequeue2(self):
        item = self.peek()
        self._head += 1
        return item
    
    #this has a lower running time but increases memory head
    #so periodically we have to remove items

    def dequeue3(self):
        item = self.peek()
        self._head += 1
        if self._head > len(self._L) // 2:
            self._L = self._L[self._head:]
            self.head = 0
        return item
    
    #this is the lazy item. Its upside is it's fast, but it has a few downsides:
    #1) You have to write a new list eveytime you move
    #2) This also takes memory head

     