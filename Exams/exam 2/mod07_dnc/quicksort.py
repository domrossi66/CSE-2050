import random

def quicksort(L):
    """Sorts L using quicksort. Best case: O(nlogn); worst: O(n^2)"""

    def _quicksort(L, left, right):
        """Helper function for quicksort"""
        if right-left<=1: return                        # Base case

        pivot = partition_rand(L, left, right) # Partition around pivot

        _quicksort(L, left, pivot)        # qsort left
        _quicksort(L, pivot+1, right)     # qsort right
    
    _quicksort(L, left=0, right=len(L))

def partition_rand(L, left, right):
    """Partitions with random element as pivot"""
    # Initialize indices
    pivot = random.randrange(left, right)
    L[pivot], L[right-1] = L[right-1], L[pivot]
    i, j, pivot = left, right-2, right-1

    # Partition around the pivot
    while i < j:
        while L[i] < L[pivot]: i += 1
        while i < j and L[j] >= L[pivot]: j -= 1
        if i < j: L[i], L[j] = L[j], L[i]

    # if needed to handle case where right-left=1 (2 item list)
    if L[pivot] <= L[i]:
        L[i], L[pivot] = L[pivot], L[i]
        pivot = i

    return pivot