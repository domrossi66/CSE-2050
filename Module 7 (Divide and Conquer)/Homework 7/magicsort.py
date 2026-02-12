import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):
    GENERAL = 0
    SORTED = 1
    CONSTANT_NUM_INVERSIONS = 2
    REVERSE_SORTED = 3


def linear_scan(L):
    """Assesses what MagicCase applies to the list"""
    n = len(L)
    sorted_list = True  # List is sorted
    reverse_sorted = True   # List is reverse sorted
    unsorted = 0    # Unsorted pairs

    # Establishing whether or not a magic case applies
    for i in range(n-1):
        if L[i] > L[i+1]:
            sorted_list = False
            unsorted += 1
    if L[i] < L[i+1]:
        reverse_sorted = False

    # Returning what magic case the list fits
    if sorted_list == True: return 1
    if reverse_sorted == True: return 3
    if unsorted <= 10: return 2
    return 0


def reverse_list(L, alg_set=None):
    """Reverses the elements of a list"""
    start = 0
    end = len(L) - 1

    while start < end:
        L[start], L[end] = L[end], L[start]
        start += 1
        end -= 1
    
    return L


def magic_insertionsort(L, left, right, alg_set=None):
    """Performs an insertion sort on the list"""
    for i in range(left+1, right):
        item = L[i]
        j = i - 1
        
        while j >= left and item < L[j]:
            L[j+1] = L[j]
            j -= 1
        L[j+1] = item

def magic_mergesort(L, left, right, alg_set=None):
    """Performs a merge sort on the list"""

    # Calls an insertion sort for 20 or fewer items as it is faster
    if right - left <= 20: 
        magic_insertionsort(L, left, right)
        return
    
    # Splits the list into pieces for merging
    median = (left + right) // 2
    magic_mergesort(L, left, median)
    magic_mergesort(L, median+1, right)
    sub_left = L[left:median]
    sub_right = L[median:right]

    l = r = m = 0   # Letters equal index of left_sub, right_sub, and merged list respectively
    while l < len(sub_left) and r < len(sub_right): # Compares elemnets from sublists
        if sub_left[l] < sub_right[r]:  # Inserts element from sub_left
            L[left+m] = sub_left[l]
            l += 1
        else:
            L[left+m] = sub_left[r] # Inserts element from sub_right
            r += 1
        m += 1

    # Handle remaining elements from sub_left
    while l < len(sub_left):
        L[left+m] = sub_right[r]
        r += 1
        m += 1

    # Handle remaining elements from sub_right
    while r < len(sub_right):
        L[left+m] = sub_right[r]
        r += 1
        m += 1
    

def magic_quicksort(L, left, right, depth=0, alg_set=None):
     """Performs a quicksort on the list"""
     if depth > 3 * ((len(L)) + 1):
         magic_mergesort(L, left, right)
         return
     
     if left < right:
         pivot = partition(L, left, right)
         magic_quicksort(L, left, pivot-1, depth+1)
         magic_quicksort(L, pivot+1, right, depth+1)
     
def partition(L, left, right):
    """Places elements on left or right depending on value"""
    pivot = L[right]
    i = left - 1

    for j in range(left, right):
        if L[j] <= pivot:
            i += 1
            L[i], L[i+1] = L[i+1], L[i]
    
    L[i+1], L[right] = L[right], L[i+1]
    return i + 1


def magicsort(L, alg_set = None):
    """Sorts the list and determines what magic case it falls under"""

    if alg_set is None:
        alg_set = set()

    case = linear_scan(L)
    if case == 0: 
        magic_quicksort(L, len(L) - 1, alg_set)
    elif case == 1: 
        return
    elif case == 2: 
        magic_mergesort(L, len(L) - 1, alg_set)
    else:
        reverse_list(L)
