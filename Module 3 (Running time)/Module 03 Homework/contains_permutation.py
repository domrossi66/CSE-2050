def contains_permutation(input_string, pattern):
    """Sees if there is a permutation in a string"""
    count = 0
    for char in input_string:
        if char in pattern:
            count += 1
            if count == len(pattern):
                return True
        else:
            count= 0
    return False 