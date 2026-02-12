from dynamic_fc import dyn_fewest_coins # Dynamic prog soln used for quick testing


def fewest_coins_greedy(amt, coins):
    """Tries to find minimum coins to make amt using greedy approach"""
    coins.sort(reverse = True) #sort coins in reverse order
    n_coins = 0 
    while amt > 0:
        for coin in coins:
            n_coins += amt // coin  #how many times a coin can go into amt without going over
            amt = amt % coin        #the amount left after using x amount of coins
    return n_coins

def fewest_coins_recr(amt, coins):
    """Recurisve solution will explore every possible path"""
    if amt in coins: return 1
    min_coins = float('inf')
    for coin in coins:
        if coin < amt:
            n_branch = 1 + fewest_coins_recr(amt - coin, coins)
            if n_branch < min_coins:
                min_coins = n_branch

def fewest_coins_memo(amt, coins, solved = dict()):
    if amt in solved: return solved[amt]
    elif amt in coins:
        solved[amt] = 1
        return solved[amt]
    
    solved[amt] = float("inf") #initialize with a guess for the optimum
    for coin in coins:
        if coin < amt:
            n_branch = 1 + fewest_coins_memo(amt - coin, coins, solved)

            if n_branch < solved[amt]:
                solved[amt] = n_branch
    
    return solved[amt]

if __name__ == '__main__':
    # Define which functions we want to test
    fns = [fewest_coins_greedy]

    # Try a few different amounts
    for amt in [50, 59, 63]:
        print(f"amt = {amt}")

        # Try 2 different coin lists
        for coins in [[1, 5, 10, 25], [1, 5, 10, 13, 21, 25]]:
            print(f"\tcoins = {coins}")

            # Test each function
            for fn in fns:

                # Use try/except so we can keep going on AssertionErrors
                try:
                    assert fn(amt, coins) == dyn_fewest_coins(amt, coins) # Note how we use a known
                    print(f"\t\t{fn.__name__} works!")                          # correct alg (dyn_fewest_coins)
                                                                                # to generate correct answers

                except AssertionError:
                    print(f"\t\t{fn.__name__} fails.")
