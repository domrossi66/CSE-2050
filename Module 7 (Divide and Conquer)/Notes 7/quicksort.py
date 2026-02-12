import random

def quicksort(L):
    pass

def partition(L, left=0, right=None):
    pass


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