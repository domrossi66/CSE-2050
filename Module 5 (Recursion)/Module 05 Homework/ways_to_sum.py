def ways_to_sum_memo(n, total):
    """Finds how many combos of dice rolls sum to a total using recursion"""
    solved = {}
    if total in solved:
        return solved[total]        #returns the value if its already solved
    if total == 0:                  #only one way to get 0...roll 0
        return 1
    if total < 0:                   #no ways to solve if its less than 0
        return 0
    count = 0
    for i in range(1, n+1):         #count possible combos for each roll
        count += ways_to_sum_memo(n, total-i) #recursive counts
    solved[total] = count           #stores calculated values in the solved
    return count


def ways_to_sum_tab(n, total):
    """Finds how many combos of dice rolls sum to a total using tabulation"""
    solved = [0] * (total + 1)              #table stores each possible combo
    solved[0] = 1                           #one way to get 0...roll 0
    for i in range(1, total + 1):           
        for j in range(1, n + 1):
            if i - j >= 0:                  #if j is less than it adds the combos
                solved[i] += solved[i - j]  #adds to the list of possible combos
    return solved[total]