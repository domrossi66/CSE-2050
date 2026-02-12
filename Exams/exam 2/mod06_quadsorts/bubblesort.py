def bubblesort(L):
    """Sorts L using bubblesort
    Optimizations:
        * only use n-1 outer loops. Once n-1 items are in their final position,
          then the last object must also be in it's final position

        * use range(n-1-i) in the inner loop, since final n-i items are
          already sorted

        * use "made_swaps" flag to short circuit if we are finished early.
          This makes the alg "adaptive" - it is O(n) on some lists.
    """
    n = len(L)

    for i in range(n-1):
        made_swaps = False

        # bubble items up
        for j in range(n-1-i):
            if L[j] > L[j+1]:
                made_swaps = True
                L[j], L[j+1] = L[j+1], L[j]

        # short circuit if finished
        if not made_swaps: return
