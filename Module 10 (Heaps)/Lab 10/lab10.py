# This file empty on purpose - add the correct classes/methods below
class Entry:

    def __init__(self, item, priority):
        """Initalizes new entry"""
        self.item = item
        self.priority = priority

    def __lt__(self, other):
        """Checks if self has a lower priority than other"""
        return self.priority < other.priority
    
    def __eq__(self, other):
        """Checks if self and other have the same priority and item"""
        return self.item == other.item and self.priority == other.priority
    
class PQ_UL:

    def __init__(self):
        """Initializes new priority queue"""
        self.pq = []

    def __len__(self):
        """Returns the number of nodes in the PQ"""
        return len(self.pq)
    
    def insert(self, item, priority):
        """Inserts an item into the PQ"""
        new_entry = Entry(item, priority)
        self.pq.append(new_entry)

    def find_min(self):
        """Returns entry with minimum priority"""
        if not self.pq: return None
        min = float("inf")
        min_entry = None
        for i in range(len(self.pq)):
            if self.pq[i].priority < min:
                min = self.pq[i].priority
                min_entry = self.pq[i]
        return min_entry
    
    def remove_min(self):
        """Removes and returns entry with minimum priority"""
        if not self.pq: return None
        min = float("inf")
        min_entry = None
        for i in range(len(self.pq)):
            if self.pq[i].priority < min:
                min = self.pq[i].priority
                min_entry = self.pq[i]
        self.pq.remove(min_entry)
        return min_entry
    
class PQ_OL:

    def __init__(self):
        """Initializes a new PQ"""
        self.pq = []

    def __len__(self):
        """Returns the number of nodes in the PQ"""
        return len(self.pq)
    
    def insert(self, item, priority):
        """Inserts item into the PQ"""
        new_entry = Entry(item, priority)
        for i, entry in enumerate(self.pq):
            if new_entry < entry:
                self.pq.insert(i, new_entry)
                return
        self.pq.append(new_entry)
            
    def find_min(self):
        """Returns entry with the minimum priority"""
        if not self.pq: return None
        return self.pq[0]
    
    def remove_min(self):
        """Removes and returns entry with the minimum priority"""
        if not self.pq: return None
        return self.pq.pop(0)