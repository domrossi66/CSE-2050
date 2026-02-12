
def remove_characters(input_string, to_remove):
    """Takes a string and returns it without the desired letters"""
    n = set(to_remove)
    des_str = "" #"desired string". input_string without the letters in to_remove
    for char in input_string:       
        if char not in n:         
            des_str += char       
    return des_str