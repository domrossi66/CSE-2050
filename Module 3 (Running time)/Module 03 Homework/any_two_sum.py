
def any_two_sum(numbers, total):
    """Returns whether any two numbers in a list add up to the desired sum"""
    new_dict = {} #track values we used so far
    for i in range(0, len(numbers)): #traverse the lsit
        amount = total - numbers[i] #subtract the current index from the total
        if amount not in new_dict.values():
            new_dict[i] = numbers[i] 
        else:
            return True #returns true if the number is in the total
    return False