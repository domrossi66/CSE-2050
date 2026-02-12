#all the main sorting algorithms have a worst/avg case of O(n^2)
#all the main sorting algorithms have a memory overhead of O(1)
#algorithm is adaptive if best case is better than worst case

def is_sorted(L):
    """Sorts a list"""
    n = len(L)
    for i in range(n-1):
        if L[i] > L[i+1]:
            return False
    return True

def is_sorted_short(L):
    """Sorts in one line"""
    return not any (L[i] > L[i+1] for i in range(len(L-1)))

def bubblesort(L):
    """Swaps pairs when they are unsorted
    It also doesn't work because the largest number will end up being last"""
    #best case O(n)
    n = len(L)
    for i in range(n-1):
        if L[i] > L[i-1]:
            L[i], L[i-1] = L[i-1], L[i]

def selectionsort(L):
    """Find the next biggest item and move it to the end"""
    #best case O(n^2)
    n = len(L)
    for i in range(n-1):
        idx_max = 0
        item_max = L[idx_max]

        for j in range(1, n-i):
            if L[j] > item_max:
                idx_max = j
                item_max = L[idx_max]

def insertionsort(L):
    """The king of sorting algorithms"""
    #best case O(n)
    n = len(L)
    for i in range(n-1):
        j = n - 2 -i    #2nd to last item
        item = L[j]     #save for later

        #shift until we:
        # * get to the end of list
        # * find a bigger or equal item

        while j < n-1 and item > L[j+1]:
            L[j] = L[j+1]
            j += 1
            L[j] = item

    #this is the fastest sort with lists n items <= 20