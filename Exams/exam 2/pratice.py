import unittest
import random

def bin_search(L, item):
    """Recursive call to the binary search"""
    return _bin_search(L, item, left = 0, right = len(L))

def _bin_search(L, item, left, right):
    """Performs a binary search on a list L"""
    if right - left == 0: return False

    idx_med = (left+right)//2
    item_med = L[idx_med]

    if item == item_med: return True
    elif item < item_med: return _bin_search(L, item, left, idx_med)
    else: return _bin_search(L, item, idx_med+1, right)

def binsearch_iter(L, item, left, right):

    left = 0
    right = len(L)
    
    while right - left > 0:

        idx_med = (left+right)//2
        item_med = L[idx_med]

        if item == item_med: return True
        elif item < item_med: right = idx_med
        else: left = idx_med+1

    return False

# FEWEST COINS
def fewestcoins_recr(coins, amt, solved = dict()):
    """Finds the fewest coins that amounts to a sum"""
    solved = {coin:1 for coin in coins}
    return fewestcoins_memo(coins, amt, solved)

def fewestcoins_memo(coins, amt, solved):
    """Helper function for fewestcoins_recr()"""
    if amt in coins: return solved[amt]
    solved[amt] = float("inf")

    for coin in coins:
        if coin < amt:
            n_branch = 1 + fewestcoins_memo(coins, amt-coin, solved)
            if n_branch < solved[amt]:
                solved[amt] = n_branch

    return solved[amt]

def fewestcoins_dyn(coins, amt):
    """Finds the fewests coins that amounts to a sum (uses tabulation)"""
    min_coins = [None] * (amt+1)

    for cents in range(amt+1):
        
        min_coins[amt] = cents

        for c in coins:
            if c <= cents:
                potential_min = min_coins[cents-c] + 1
                if potential_min < min_coins[c]:
                    min_coins[c] = potential_min

    return min_coins[amt]               
                

# SORTING ALGORITHMS
def bubble_sort(L):
    """Performs a bubble sort on a list L"""
    n = len(L)

    for i in range(n-1):
        made_swaps = False

        for j in range(n-1-i):
            if L[j] > L[j+1]:
                made_swaps = True
                L[j], L[j+1] = L[j+1], L[j]

        if not made_swaps: break

def selection_sort(L):
    """Performs a selection sort on a list L"""
    n = len(L)

    for i in range(n-1):

        idx_max = 0
        item_max = L[idx_max]

        for j in range(n-i):
            if L[j] > item_max:
                idx_max = j
                item_max = L[idx_max]

        L[j], L[idx_max] = L[idx_max], L[j]
                
def insertion_sort(L):
    """Performs an insertion sort on a list L"""
    n = len(L)

    for i in range(n-1):
        j = n-1-i
        item = L[j]

        while j < n-1 and item > L[j+1]:
            L[j] = L[j+1]
            j += 1

    L[j] = item
        
def mergesort(L):
    """Performs a merge sort on a list L"""
    if len(L) <= 1: return L
    
    median = len(L)//2
    left = mergesort(L[:median])
    right = mergesort(L[median:])

    merge(L, left, right)
    return L

def merge(L, left, right):
    """Merges left and right together after splitting"""
    i,j = 0,0
    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            L[i+j] = left[i]
            i+=1
        else:
            L[i+j] = right[j]
            j+=1
    
    L[i+j:] = left[i:] + right[j:]


def quicksort(L, left=0, right=None):
    """Performs a quicksort on a list L"""
    pass

def quickselect(L, k):
    """Finds the kth biggest item in L"""
    pass
    
def partition_rand(L, left, right):
    """Partitions with a random element as the pivot"""
    pass


# HASHING
class Entry:

    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"Entry: {self.key}, {self.value}"

    def __eq__(self, other):
        return self.key == other.key
    
    def __hash__(self):
        return hash(self.key)

class HashMap:

    def __init__(self):
        self._min_buckets = 8
        self._n_buckets = 8
        self._len = 0
        self._min_alpha = 0.5
        self._max_alpha = 2
        self._L = [[] for i in range(self._n_buckets)]

    def __setitem__(self, key, value):
        new_entry = Entry(key,value)
        idx = hash(new_entry) % self._n_buckets
    
        for entry in self._L:
            if entry == new_entry:
                self._L[entry] = new_entry
                return
        self._L.append(new_entry)
        self._len += 1

    def __getitem__(self):
        pass

    def __len__(self):
        return self._len
    
    def __contains__(self, key):
        new_entry = Entry(key,None)
        idx = hash(new_entry) % self._n_buckets
        return new_entry in self._L[idx]

    def pop(self, key):
        pass


    def _rehash(self, new_buckets):
        self._n_buckets = new_buckets
        new_L = [[] for i in range(self._n_buckets)]

        for bucket in self._L:
            for entry in bucket:
                idx = hash(entry) % self._n_buckets
                new_L[idx].append(entry)

        self.L = new_L

        

# LINKED LIST
class LLNode:

    def __init__(self, data, link):
        self.data = data
        self.link = link

    def __len__(self):
        if self.link is None:
            self._len = 1
        return 1 + len(self.link)
    
    def __repr__(self):
        return '->'.join(self._repr([]))
    
    def _repr(self, item_list):
        pass

    def get_tail(self):
        if self.link is None:
            return self.data
        else:
            return self.link.get_tail()
        
    def add_last(self, item):
        if self.link is None:
            self.link = LLNode(item)
        else:
            return self.link.add_last(item)

    def sum_all(self):
        return (self.data + self.link.sum_all() if self.link is not None else 0)
    
    def contains(self, item):
        if self.data == item: return True
        if self.link is None: return False
        return self.link.contains(item)

    def remove_all(self, item):
        pass
    
    def reverse(self):
        pass
        
# TEST SEARCH FACTORY
class SortingTestFactory:

    def setUp(self, sorting_alg):
        self.sorting_alg = sorting_alg

    def assertSorts(self, L):
        L_expected = sorted(L)
        self.sorting_alg(L)
        self.assertEqual(L_expected, L)

    # Test different types of lists
    def test_empty(self):
        L = []
        self.assertSorts(L)

    def test_one(self):
        L = [3]
        self.assertSorts(L)

    def test_arbitrary(self):
        pass

    def test_random(self):
        pass

    def test_sorted(self):
        n = 100
        L = [i for i in range(0,n)]
        self.assertSorts(L)

    def test_reverse_sorted(self):
        n = 100
        L = [n-i for i in range(0,n)]
        self.assertSorts(L)

class TestBubble(SortingTestFactory, unittest.TestCase):    
    def setUp(self):
        return SortingTestFactory.setUp(self, bubble_sort)
    
class TestSelection(SortingTestFactory, unittest.TestCase):
    def setUp(self):
        return SortingTestFactory.setUp(self, selection_sort)
    
class TestInsertion(SortingTestFactory, unittest.TestCase):
    def setUp(self):
        return SortingTestFactory.setUp(self, insertion_sort)


# CLASS CODE
def factorial(n):
    if n == 0: return 1
    return n * factorial(n-1)

def factorial_iter(n):
    product = 1
    for i in range(1, n+1):
        product *= i
    return product

def factorial_tab(n):
    sols = [None for i in range(n+1)]
    sols[0] = 1
    for i in range(n+1):
        sols[i] = i*sols[i-1]
    return sols[n]

def find_max(L):
    max_item = L[0]
    for i in range(len(L)):
        if L[i]>max_item:
            max_item = L[i]
    return max_item


if __name__ == "__main__":
    print(factorial_iter(4))

