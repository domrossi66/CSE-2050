def binarysearch(L, item):
    """Returns True iff item is in L"""
    return _binarysearch(L, item, idx_left = 0, idx_right = len(L))

def _binarysearch(L, item, idx_left, idx_right):
    """Helper function, so user doesn't have to specify idx_left and idx_right"""
    # Base case - empty sublist
    if idx_right - idx_left == 0: return False

    # Find median
    idx_med = (idx_right+idx_left)//2
    item_med = L[idx_med]

    if item == item_med: return True
    elif item < item_med: return _binarysearch(L, item=item, idx_left = idx_left, idx_right = idx_med)
    else: return _binarysearch(L, item=item, idx_left=idx_med+1, idx_right=idx_right)


def binarysearch_iter(L, item):
    """Returns True iff item is in L"""
    # initialize parms
    idx_left = 0
    idx_right = len(L)
    
    while idx_right - idx_left > 0:
        # Find median
        idx_med = (idx_right + idx_left) // 2
        item_med = L[idx_med]

        # Return true or cut list in half
        if item == item_med: return True
        elif item < item_med: idx_right = idx_med
        else: idx_left = idx_med+1

    # item wasn't found
    return False