def fewestcoins_dyn(amt, coins):
    """Bottom-up dynamic programming approach"""
    #Generate a list of sub problems to solve
    min_coins = [None] * (amt + 1) 
    # e.g. for amt=10:
    # min_coins: [None, None, None, None, None, None, None, None, None, None, None]
    #   idx/amt:     -     1,    2,    3,    4,    5,    6,    7,    8,    9,   10

    #Iterate over every amount of change up to amt_in_cents
    for cents in range(amt + 1):
        # Worst case: all pennies
        min_coins[cents] = cents 

        # Check with every coin if we can do better
        for c in coins:  
            if c <= cents:
                potential_min = min_coins[cents-c] + 1 # Maybe better? 
                if potential_min < min_coins[cents]:
                    min_coins[cents] = potential_min    

    return min_coins[amt]


def fewestcoins_recr(amt, coins):
    """Recursive, but uses memoization to avoid redundant solutions"""
    solved = {coin:1 for coin in coins} # can make any amt in coins w/ 1 coin
    return _fewest_coins_memo(amt, coins, solved)

def _fewest_coins_memo(amt, coins, solved):
    """Helper function, since we need to init a mutable (sovled) at the top of every problem"""
    # Base case - already solved this
    if amt in solved: return solved[amt]

    # Otherwise, start guess at infinity
    solved[amt] = float('inf')

    # explore every branch from here, find minimum
    for coin in coins:
        if coin < amt:
            n_coins_branch = 1 + _fewest_coins_memo(amt-coin, coins, solved)
            if n_coins_branch < solved[amt]:
                solved[amt] = n_coins_branch

    # we've found the optimal for amt - return it
    return solved[amt]