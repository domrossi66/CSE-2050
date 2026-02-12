import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):
    GENERAL = 0
    SORTED = 1
    CONSTANT_NUM_INVERSIONS = 2
    REVERSE_SORTED = 3


def linear_scan(L):
    """return the MagicCase that applies to list L."""
    sorted_flag = True
    reverse_sorted_flag = True
    #check if list is sorted or reverse sorted
    for i in range(len(L) - 1):
        if L[i] > L[i+1]:
            sorted_flag = False
        if L[i] < L[i+1]:
            reverse_sorted_flag = False

    #return proper magiccase for sorted and reverse sorted
    if sorted_flag:
        return MagicCase.SORTED
    elif reverse_sorted_flag:
        return MagicCase.REVERSE_SORTED

    #fewer than 10 adjacent elements inverted
    count = 0
    for i in range(len(L) - 1):
        if L[i] > L[i+1]:
            count += 1
    if count < INVERSION_BOUND:
        return MagicCase.CONSTANT_NUM_INVERSIONS

    #no cases apply
    return MagicCase.GENERAL


def reverse_list(L, alg_set=None):
    """reverse the list in place with O(n) time."""
    #establish pointers
    left = 0
    right = len(L) - 1

    while left < right:
        #swap elements
        L[left], L[right] = L[right], L[left]
        #move pointers
        left += 1
        right -= 1
    return L

def magic_insertionsort(L, left, right, alg_set=None):
    """use insertion sort to sort only from left to right indices in O(n) average and O(n^2) worst time."""
    #traverse through left to right indices
    for i in range(left+1, right+1):
        key = L[i] #set key 
        j = i-1 #j is one element before key
        while j >= left and key < L[j]:
            L[j+1] = L[j] #move elements greater than key one position ahead of their current position
            j -= 1
        L[j+1] = key #set key as greatest element so far
    return L


def magic_mergesort(L, left, right, alg_set=None):
    """use merge sort to sort only from left to right indices with O(nlogn) worst time."""
    sublist = L[left:right+1]

    #call magic_insertionsort if sublist lessthan or equal to 20 items
    if len(sublist) <= 20:
        magic_insertionsort(L, left, right)
        return
    
    #base case
    if left >= right:
        return
    
    #divide
    mid = len(sublist) // 2

    #conquer
    magic_mergesort(L, left, mid) #call magic_mergesort function on both halves of sublist
    magic_mergesort(L, mid + 1, right)

    #combine
    merge(L, left, mid, right)

def merge(L, left, mid, right):
    """seperate function to handle merging."""
    A = L[left:mid + 1]
    B = L[mid + 1:right + 1]

    i = 0 #index into side A
    j = 0 #index into side B
    k = left #index into original list L

    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            L[k] = A[i]
            i += 1
        else:
            L[k] = B[j]
            j += 1
        k += 1
    #add any remaining elements once list empty
    while i < len(A):
        L[k] = A[i]
        i +=1
        k += 1
    while j < len(B):
        L[k] = B[j]
        j += 1
        k += 1


def magic_quicksort(L, left, right, depth=0, alg_set=None):
    """use quicksort to sort only from left to right indices, use last item in sublist as pivot."""
    sublist = L[left:right+1]
    if len(sublist) <= 20:
        magic_insertionsort(L, left, right)
        return
    
    #base case
    if left >= right:
        return
    
    #switch to merge if max_depth exceeded
    max_depth = math.ceil(math.log2(len(sublist))) + 1
    if depth > 2 * max_depth:
        magic_mergesort(L, left, right)
        return
    
    #find pivot
    pivot = L[right]
    #pointer
    i = left - 1

    #partitioning: traverse through list and compare each element with pivot
    for j in range(left, right):
        if L[j] <= pivot:
        #if element smaller than pivot, swap with greater element pointed by i
            i += 1
            L[i], L[j] = L[j], L[i]
    L[i+1], L[right] = L[right], L[i+1]

    partition_index = i+1
 
    # Recursive call on the left of pivot
    magic_quicksort(L, left, partition_index - 1, depth + 1)
    # Recursive call on the right of pivot
    magic_quicksort(L, partition_index + 1, right, depth + 1)
    

def magicsort(L, alg_set=None):
    """determine which magiccase list falls under and call functions accordingly."""
    if alg_set is None:
        alg_set = set()

    case = linear_scan(L)
    #sorted
    if case == MagicCase.SORTED:
        return L
    #reverse sorted
    elif case == MagicCase.REVERSE_SORTED:
        reverse_list(L)
    #linear time insertion sort
    elif case == MagicCase.CONSTANT_NUM_INVERSIONS:
        magic_insertionsort(L, 0, len(L) - 1, alg_set)
    #quicksort for general case
    elif case == MagicCase.GENERAL:
        magic_quicksort(L, 0, len(L) - 1, alg_set)

    return L, alg_set

L = [1,5,2,7,3,4,6,8]
a = magicsort(L)
print(a)