from letters import count_letters , letter_frequency #imports the functions from letters.py

def highest_freq(file):
    '''Finds which letter has the highest frequency'''
    #dict 1: number of times each letter occurs. dict2: frequency of each letter
    dict1 = count_letters(file)
    dict2 = letter_frequency(dict1)
    max  = 0 #highest frequency
    for i in dict2.values(): #iterates through dict2, find highest frequency
        if i > max:
            max = i
    return max

print(highest_freq("frost.txt"))
    