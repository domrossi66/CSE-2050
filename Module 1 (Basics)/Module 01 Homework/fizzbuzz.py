###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################



def fizzbuzz(start, finish):

    """
    Prints numbers from start to finish, replacing when needed.

    If a number contains or is a multiple of 3, it will be replaced
    with "fizz". If the number contains or is a multiple of 5, it 
    will be replaced with "buzz". If the number is a multiple of 
    both 3 and 5, it will be replaced by "fizzbuzz"
    """
    
    for i in range(start, finish +1):
        if(i % 3 == 0 or "3" in str(i)) and (i % 5 == 0 or "5" in str(i)):
            print("fizzbuzz")
        elif(i % 3 == 0 or "3" in str(i)):
            print("fizz")
        elif(i % 5 == 0 or "5" in str(i)):
            print("buzz")
        else:
            print(i)

if __name__ == "__main__":
    min = int(input())
    max = int(input())
    fizzbuzz(min, max)