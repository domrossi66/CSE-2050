import random
import time
def bubble_sort(arr, n=None, num_swaps=0):
    """
    Sorts an array using the recursive Bubble Sort algorithm.

    Parameters:
        arr (list): The unsorted list to be sorted.
        n (int, optional): The length of the unsorted portion of the array. 
            Defaults to None, which implies the entire array length.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    if n is None:
        n = len(arr)

    #no swaps made if the list has one/zero unsorted elements
    if n == 1  or n == 0:
        return arr, num_swaps
    
    for i in range(n - 1):
        if arr[i] > arr[i + 1]: #if the number to the left > the one to the right...
            arr[i], arr[i + 1] = arr[i + 1], arr[i] #...they swap places
            num_swaps += 1  #add a swap
    return bubble_sort(arr, n - 1, num_swaps)   #keep swaping until base case
    


def selection_sort(arr, end=None, num_swaps=0):
    """
    Sorts an array using the recursive Selection Sort algorithm based on the largest element each time.
    Parameters:
        arr (list): The unsorted list to be sorted.
        end (int): The index up to which the sorting process is done.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    if end == None:
        end = len(arr)-1 

    #base case - the list is fully sorted
    if end <= 0:
        return arr, num_swaps
    
    max_index = 0
    for i in range(1, end + 1):
        if arr[i] > arr[max_index]: #current becomes max if it's bigger
            max_index = i   

    arr[end], arr[max_index] = arr[max_index], arr[end] #max elements swaps with last unsorted element
    num_swaps += 1
    
    return selection_sort(arr, end-1, num_swaps)    #recursively call function until sorted


def insertion_sort(arr, n=None, num_swaps=0):
    """
    Sorts an array using the recursive Insertion Sort algorithm.

    Parameters:
        arr (list): The unsorted list to be sorted.
        n (int, optional): The length of the unsorted portion of the array. 
            Defaults to None, which implies the entire array length.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    if n == None:
        n = len(arr) 

    #base case - only one or less unsorted thing
    if n <= 1:
        return arr, num_swaps

    #recursive call sorts previous elements
    arr, num_swaps = insertion_sort(arr, n - 1, num_swaps)

    key = arr[n-1]  #set key to the last element in unsorted portion
    j = n - 2   #j equals index of second to last element in unsorted
    while j >= 0 and arr[j] > key: 
        arr[j + 1] = arr[j] #
        j -= 1
        num_swaps += 1
    arr[j+1] = key  #insert last element after j

    return arr, num_swaps