def insertionsort(L):
    """Sorts L using insertion sort.
    Invariant: after i outer loops, the final i items are sorted (but not 
               neccessarily in their final positions)
    """
    n = len(L)

    for i in range(n-1):
        # Extract next item to be sorted
        j = n-2-i
        item = L[j]

        # Shift everything smaller one left
        while j < n-1 and item > L[j+1]:
            L[j] = L[j+1]
            j+=1

        # write item to it's new position
        L[j] = item