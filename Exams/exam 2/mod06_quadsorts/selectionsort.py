def selectionsort(L):
    """Sorts L using selection sort.
    Invariant: after i outer loops, the i biggest items are in their final,
               sorted positions.
    """
    n = len(L)

    for i in range(n-1):
        # Find the biggest item
        idx_max = 0
        item_max = L[idx_max]

        for j in range(n-i):
            if L[j] > item_max:
                idx_max = j
                item_max = L[idx_max]

        # swap the biggest to the end of this sublist
        L[j], L[idx_max] = L[idx_max], L[j]


def selection_sort_practice(L):
    """Practicing coding a selection sort"""

    n = len(L)

    for i in range(n-1):
        idx_max = 0
        item_max = L[idx_max]

        for j in range(n-i):
            if L[j] > item_max:
                idx_max = j
                item_max = L[idx_max]
        
        L[j], L[idx_max] = L[idx_max], L[j]