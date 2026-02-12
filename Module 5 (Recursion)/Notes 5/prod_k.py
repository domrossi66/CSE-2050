def factorial(k):
    """Iterative way to find the factorial of k"""
    total = 1
    for i in range(k):
        total *= (i+1)
    return total

def factorial_recr(k):
    """Recursive way to find the factorial of k"""
    if k == 0: return 1 #base case
    return k * factorial_recr(k-1)

def fib_memo(k):
    """This lets us call _fib_memo without calling the dictionary for every number in the sequence"""
    return _fib_memo(k, {0:1, 1:1})

def _fib_memo(k, solved = None):
    """Solves fibonacci numbers using memoization, remembering the path we've been down before"""
    if solved is None:
        solved = {0:1, 1:1}
    if k in solved: return solved[k]
    solved[k] = fib_memo(k-1,solved) + fib_memo(k-2, solved)
    return solved[k]

def fibo_bad(k, solved = {0:1, 1:1}):
    """Make solved = None"""
    pass

if __name__ == '__main__':
    # Set up functions + solutions
    fns = [factorial, factorial_recr]
    factorials = {0:1, 1:1, 2:2, 3:6, 4:24, 5:120, 6:720,} # answer dictionary for first 7 numbers

    # test all functions
    for fn in fns:
        for k in factorials:
            assert fn(k) == factorials[k]
        print(f"{fn.__name__} works!")
    
    # use known correct fun (factorial) to generate answers for new func (factorial_recr)
    for i in range(100):
        assert factorial_recr(i) == factorial(i)
    print("recursive works up to 100")