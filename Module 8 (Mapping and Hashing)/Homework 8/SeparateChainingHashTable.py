from UniqueLinkedList import UniqueLinkedList

class SeparateChainingHashTable:
    def __init__(self, MINBUCKETS=2, MINLOADFACTOR=0.5, MAXLOADFACTOR=1.5):
        """initilizes buckets and load factors"""
        self._n_buckets = [UniqueLinkedList() for i in range(MINBUCKETS)]  # Create initial buckets
        self._len = 0  # Number of items
        self._MINBUCKETS = MINBUCKETS
        self._MINLOADFACTOR = MINLOADFACTOR
        self._MAXLOADFACTOR = MAXLOADFACTOR

    def __len__(self):
        """Gets the length of the list"""
        return self._len
    
    def __setitem__(self, key, value):
        """Sets a new key value pair to the list"""
        idx = hash(key) % len(self._n_buckets)  # Determine bucket index
        num_added = self._n_buckets[idx].add(key,value) # Add to appropriate bucket
        self._len += num_added

    def __getitem__(self, key):
        """Gets a key from list"""
        idx = hash(key) % len(self._n_buckets)  
        return self._n_buckets[idx].get(key)    # Gets item from that bucket

    def __contains__(self, key):
        """Sees if the list contains a certain key"""
        idx = hash(key) % len(self._n_buckets)  
        return key in self._n_buckets[idx]  # True if list contains key, False otherwise

    def pop(self, key):
        """Removes key from list"""
        idx = hash(key) % len(self._n_buckets)
        self._n_buckets[idx].remove(key)    # Removes the key from its bucket

    def get_loadfactor(self):
        """Finds the current load factor"""
        alpha = self._len / self._n_buckets
        if self._MINLOADFACTOR > alpha or alpha >= self._MAXLOADFACTOR:
            raise ValueError("Load factor is not appropriate")
        return alpha