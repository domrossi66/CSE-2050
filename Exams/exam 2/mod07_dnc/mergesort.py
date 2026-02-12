def mergesort(L):
    """Sorts w/ merge sort
    
        Inputs
        ------
            L: list
                unsorted list

        Output
        ------
            None
                No output, but L is sorted
    """

    if len(L) <= 1: return L    # base case: L is trivially sorted if empty or 1 item

    i_median = len(L)//2
    L_left = mergesort(L[:i_median])   # merge_sort() eventually returns sorted left half
    L_right = mergesort(L[i_median:])  # merge_sort() eventually returns sorted right half

    merge(L, L_left, L_right)           # L is now sorted in linear time

    return L



def merge(L, L_left, L_right):
    """Merges sorted lists L_left and L_right into L"""

    # Zip together until one list is fully written
    i, j = 0, 0
    while i < len(L_left) and j < len(L_right):
        if L_left[i] <= L_right[j]:
            L[i+j] = L_left[i]
            i += 1
        else:
            L[i+j] = L_right[j]
            j += 1

    # Write remaining items at the end of L  
    L[i+j:] = L_left[i:] + L_right[j:]