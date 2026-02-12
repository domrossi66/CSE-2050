import random

def quicksort(L):
    return _quicksort(L, left = 0, right = len(L))

def _quicksort(L, left, right):
    #Base case - sublist has 0 or 1 items
    if right - left <= 1: return

    # Partition
    partition(L, left, right)

    # REcursively sort left and right halves
    _quicksort(L, left, pivot)
    _quicksort(L, pivot + 1, right)

def partition(L, left=None, right=None):
    if left is None: left = 0
    if right is None: right = len(L)

    # Initilize left counter, right counter, and pivot indicies
    # Until they overlap
    #   * Find the first big item on the left
    #   * Find the first small item on the left
    #   * Swap if necessary
    # Swap pivot into its new position
    # Return that position for quick sort

    pivot = right - 1
    i = left
    j = right

    while i < j:
        while L[i] < L[pivot]: i += 1
        while j > i and L[j] >= L[pivot]: j -= 1
        if L[i] > L[j]:
            L[i], L[j] = L[j], L[i]
    
    if L[pivot] <= L[i]:
        L[pivot], L[i] = L[i], L[pivot]     #moves the pviot to the spot it needs to be after traversing the list
        pivot = i
        return pivot


if __name__ == '__main__':
    L = [7, 3, 6, 5, 2, 1, 0, 4]
    pivot = partition(L)
    #       idx: 0  1  2  3  4  5  6  7
    assert L == [0, 3, 1, 2, 4, 6, 7, 5]
    assert pivot == 4


    ## Sort left
    pivot = partition(L, left=0, right=pivot)
    #       idx: 0  1  2  3  4  5  6  7
    assert L == [0, 1, 2, 3, 4, 6, 7, 5]
    assert pivot == 2

    ## Sort left
    pivot = partition(L, left=0, right=pivot)
    #       idx: 0  1  2  3  4  5  6  7
    assert L == [0, 1, 2, 3, 4, 6, 7, 5]
    assert pivot == 1

    ## Sort right
    pivot = partition(L, left=5, right=len(L))
    #       idx: 0  1  2  3  4  5  6  7
    assert L == [0, 1, 2, 3, 4, 5, 7, 6]
    assert pivot == 5

    ## Sort right
    pivot = partition(L, left=pivot+1, right=len(L))
    #       idx: 0  1  2  3  4  5  6  7
    assert L == [0, 1, 2, 3, 4, 5, 6, 7]
    assert pivot == 6

    # ### Quicksort Tests ###
    # # Works on a lot of random lists
    # for repeat in range(100):
    #     # Setup lists
    #     n = 1000
    #     L = [random.randint(0, n) for i in range(n)]
    #     L2 = L[:]
        
    #     # Sort
    #     L2.sort()
    #     quicksort(L)
        
    #     # Test
    #     assert L == L2

    # # Works on arbitrary size
    # for repeat in range(100):
    #     for n in range(100):
    #         # Setup lists
    #         L = [random.randint(0, 10) for i in range(n)]
    #         L2 = L[:]

    #         # Sort
    #         L2.sort()
    #         quicksort(L)
            
    #         # Test
    #         assert L == L2

    # 0 2 3 5 1 4 6 7