class Stack:
    def __init__(self):
        """Creates a new stack object"""
        self._L = [] # list wrapper
                     # "wrapper" pattern

        self._d = dict()

    def __len__(self):
        """Returns the number of items in the stack"""
        return len(self._L) # wrapper pattern - most methods are 1 or 2 lines

    def is_empty(self):
        """Returns True iff the stack is empty"""
        return len(self) == 0

    def push(self, item):
        """Adds item to stack"""
        self._L.append(item)
        self._d[time.time()] = item

    def peek(self):
        """Returns (but does not remove) the most recent item""
        return self._L[-1] # return but do not remove

    def pop(self):
        """Removes and returns most recent item"""
        return self._L.pop()


class ListStack2:
    def __init__(self):
        """Creates a new stack object"""
        self._L = [] # list wrapper
                     # "wrapper" pattern

    def __len__(self):
        """Returns the number of items in the stack"""
        return len(self._L) # wrapper pattern - most methods are 1 or 2 lines

    def is_empty(self):
        """Returns True iff the stack is empty"""
        return len(self) == 0

    def push(self, item):
        """Adds item to stack"""
        self._L.insert(0, item)

    def peek(self):
        return self._L[-1] # return but do not remove

    def pop(self):
        """Removes and returns most recent item"""
        return self._L.pop(0)


s1 = Stack()
s2 = ListStack2()

n = 1000000
print("starting to build s1")
for i in range(n):
    s1.push(i)

print("done with s1")
print()

print("starting to build s2")
for i in range(n):
    s2.push(i)
print("done with s2")