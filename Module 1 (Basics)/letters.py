import string
def count_letters(file):
    '''Returns a dictionary of how many times a letter occurs in a file'''
    f = open(file)
    letter_count = {}
    for line in f: 
            for i in line.lower(): #makes lowercase letters
                if i in string.ascii_lowercase: #makes sure only the letters are added
                    letter_count[i] = letter_count.get(i, 0) + 1 
    f.close()
    return letter_count

def letter_frequency(letter_dict):
     '''Calculates the frequency of letter in a file'''
     frequency_dict = {} #dictionary to store letter frequencies
     count = 0 #count of all the letters in the file
     for i in letter_dict.values(): 
          count += i #iterates through letter_dict to find total number of letters 
     for i in letter_dict:
          frequency_dict[i] = letter_dict[i] / count #makes the values of frequency_dict = occurences of letter / 
     return frequency_dict                           #total letters

letter_dict = count_letters("frost.txt")
new_dict = letter_frequency(letter_dict)
print(new_dict)