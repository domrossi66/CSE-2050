from UniqueLinkedList import UniqueLinkedList

class LinearProbingHashTable:
    def __init__(self, MINBUCKETS=2, MINLOADFACTOR=0.1, MAXLOADFACTOR=0.9):
        """initilizes buckets and load factors"""
        self._n_buckets = [UniqueLinkedList() for i in range(MINBUCKETS)]  # Create initial buckets
        self._len = 0  # Number of items
        self._MINBUCKETS = MINBUCKETS
        self._MINLOADFACTOR = MINLOADFACTOR
        self._MAXLOADFACTOR = MAXLOADFACTOR

    def __len__(self):
        """Returns the length of the list"""
        return self._len
    
    def __setitem__(self, key, value):
        """Sets a key value pair to list"""
        idx = hash(key) % len(self._n_buckets)
        self._n_buckets[idx].add(key)

    def __getitem__(self, key):
        """Gets key from list"""
        idx = hash(key) % len(self._n_buckets)
        self._n_buckets[idx].get(key)

    def __contains__(self, key):
        """Sees if key is in list"""""
        idx = hash(key) % len(self._n_buckets)
        return key in self._n_buckets[idx]

    def pop(self, key):
        """Removes item from list"""
        idx = hash(key) % len(self._n_buckets)
        self._n_buckets[idx].remove(key)

    def get_loadfactor(self):
        """Gets the load factor of the list"""
        alpha = self._len / self._n_buckets
        return alpha