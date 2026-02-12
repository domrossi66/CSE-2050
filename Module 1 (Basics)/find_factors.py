def find_factors(list):
    """finds the factors of all the numbers in a given list
    
    Args:
        list: A list of numbers

    Returns: 
        A dictioanry of the factors for each number"""

    factors_dict = {}
    for i in list:
        factors = []
        for j in range(1, i + 1):
            if i % j == 0:
                factors.append(x)
            factors_dict[i] = factors
    
    return factors_dict

if __name__ == "__main__":
    print(find_factors([6,7,18,1,3]))
