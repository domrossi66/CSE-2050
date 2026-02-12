class Entry:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"Entry: {self.key}, {self.value}"
    
    def __eq__(self, other):
        return self.key == other.key
    
    def __hash__(self) -> int:
        return hash(self.key)
    
    # By default, objects inherit eq and hash from Object based on memory ID
    # If we overload eq, hashing is disabled unless we overload that as well

    class HashMap:
        def __init__(self) -> None:
            self._n_buckets = 8
            self._min_buckets = 8
            self._len = 0
            self._max_alpha = 2     # Maximum load factor
            self._min_alpha = 0.5   # Minimum load factor
            self._L = [[] for i in range(self._n_buckets)]

        def __len__(self):
            return self._len

        def __setitem__(self, key, value):
            """Sets a new item to bucket"""
            new_entry = Entry(key, value)           # Entry to be added
            idx = hash(new_entry) % self._n_buckets     # Finds the index

            for entry in self._L[idx]:          # Check for key in bucket
                if entry == new_entry:
                    self._L[idx] = new_entry    # Key alr exists - update and return
                    return
                
            self._L[idx].append(new_entry)      # Add the new item
                
            self._len += 1    # Increment the length


        def __contains__(self, key):
            """Sees if hash table contains key"""
            new_entry = Entry(key, None)
            idx = hash(new_entry) % self._n_buckets
            return new_entry in self._L[idx]
        
        def __getitem__(self,key):
            """Gets item from hash table"""
            # Avoid this - no need to go  through bucket twice
            #if key not in self: raise KeyError("This item isnt in the list you rart")

            new_entry = Entry(key, None)
            idx = hash(new_entry) % self._n_buckets

            for entry in self._L[idx]:
                if entry == new_entry:
                    return entry.value
                
            raise KeyError("This item isn't the the hash table you rart")
        
        def rehash(self, new_buckets):
            """Reahshes table"""
            self._n_buckets = new_buckets
            new_L = [[] for i in range(self._n_buckets)]

            # Go through every bucket - rehash every item in those buckets
            for bucket in self._L:
                for entry in bucket:
                    idx = hash(entry) % self._n_buckets
                    new_L[idx].append(entry)

            self._L = new_L 
        



            

