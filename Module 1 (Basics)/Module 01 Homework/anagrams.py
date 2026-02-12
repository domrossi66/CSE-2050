def is_anagram(word1, word2):

    '''Determines if 2 words are anagrams of one another'''

    if(sorted(word1) == sorted(word2)):
        return True
    else:
        return False

if __name__ == "__main__":
    word1 = input()
    word2 = input()
    is_anagram(word1, word2)