def bin_search(L, item):
    """Recursive binary search"""
    #1) Base case: sublist is empty
    if len(L) == 0: return False

    #2) Find the median
    #will always be the half the length rounded down
    idx_med = len(L) // 2       #(idx_med = "index median")

    item_med = L[idx_med]
    # naming convention: start index variables with idx_
    #start item variables with item_

    #3) Do the logic checks
    if item == item_med: return True
    elif item < item_med: return bin_search(L[:idx_med], item)
    elif item > item_med: return bin_search(L[idx_med + 1:], item)
    #python includes start but excludes stop

def bin_search_fast(L, item):
    """Binary search without slicing a list, which makes it O(logn) instead of O(n)"""
    return _bin_search_fast(L, item, idx_left = 0, idx_right = len(L))

def _bin_search_fast(L, item, idx_left, idx_right):
    """Helper function that lets us establish the left and right index values"""
    #Base case: sublist is empty
    if idx_right - idx_left == 0: return False

    #find median
    idx_med = (idx_left + idx_right) // 2
    item_med = L[idx_med]

    #do the binary search
    if item == item_med: return True
    elif item < item_med: return bin_search_fast(L, item, idx_left, idx_med)
    elif item > item_med: return bin_search_fast(L, item, idx_med + 1, idx_right)

def bin_search_iter(L, item):
    """Very fast binary search. Searches iteratively"""
    #initializing values
    idx_left = 0
    idx_right = len(L)

    #loop until we find item or get an empty sublist
    while(idx_right - idx_left > 0):
        idx_med = idx_left + idx_right // 2
        item_med = L[idx_med]
        if item == item_med: return True
        elif item < item_med: idx_right = idx_med
        elif item > item_med: idx_left = idx_med + 1