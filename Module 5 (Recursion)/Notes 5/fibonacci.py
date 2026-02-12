def fib(k):
    old, new = 1, 1 # first two fibonacci numbers
    for i in range(1, k):
        old, new = new, old+new

    return new
    
def fib_recr(k):
    if k == 0 or k ==1: return 1
    return fib_recr(k-1) + fib_recr(k-2)

def fib_memo(k, solved = {0:0, 1:1}): #dont leave this as a dict
    if k in solved:
        return solved[k]
    
    solved[k] = fib_memo(k-1) + fib_memo(k-2)
    return solved[k]

def _fibonacci_recr_memoized(k, solved):
    pass

if __name__ == '__main__':
    # Set up functions + solutions
    fns = [fib, fib_recr, fib_memo]
    fibonaccis = {0:1, 1:1, 2:2, 3:3, 4:5, 5:8, 6:13, 7:21, 8:34, 9:55, 10:89,}

    # test all functions
    for fn in fns:
        for k in fibonaccis:
            assert fn(k) == fibonaccis[k]
        print(f"{fn.__name__} works!")


    # use known correct fun (fibonacci) to generate answers for new func (fibonacci_recr)
    for i in range(100):
        fib_iter = fib(i)
        fib_recr = fib_recr(i)
        assert fib_iter == fib_recr
    print("recursive works up to 100")

    # # use known correct fun (fibonacci) to generate answers for new func (fibonacci_recr_memoized)
    # for i in range(100):
    #     fib_iter = fibonacci(i)
    #     fib_recr_memo = fibonacci_recr_memoized(i)
    #     assert fib_iter == fib_recr_memo
    # print("memoized recursive works up to 100")