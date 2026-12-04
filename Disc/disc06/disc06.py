"""CS 61A Spring 2026 | Discussion 6: Generators.

Source: https://lr2933.github.io/cs61a-spring-2026/disc/disc06/index.html
Run tests: python3 -m doctest -v disc06.py

Replace each "*** YOUR CODE HERE ***" with your solution.
Discussion prompts under Q1, Q3, and Q4 are not checked by doctest.
"""

def gen_fib():
    """Yield all Fibonacci numbers. Provided by the worksheet.

    >>> fibs = gen_fib()
    >>> [next(fibs) for _ in range(10)]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    n, add = 0, 1
    while True:
        yield n
        n, add = n + add, n


# Q1: Big Fib
#
# This expression builds a list of the first 10 Fibonacci numbers.
# Say what the lambda receives, what next does, and why the list stops at 10.
# Check yourself against the gen_fib doctest above: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34].
#
# (lambda t: [next(t) for _ in range(10)])(gen_fib())
#
# Then fill in big_fib using only names and parentheses. The worksheet blank is:
#     ________(lambda n: n > 2026, ________)
# It must evaluate to the smallest Fibonacci number that is larger than 2026.
# Useful names: map, filter, list, any, all, next, gen_fib.


def big_fib():
    """Return the smallest Fibonacci number larger than 2026.

    >>> big_fib()
    2584
    """
    "*** YOUR CODE HERE ***"
    return next(filter(lambda n: n > 2026, gen_fib()))


# Q2: Repeated

def repeated(t, k):
    """Return the first value in iterator t that appears k times in a row,
    calling next on t as few times as possible.

    >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(s, 2)
    9
    >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(t, 3)
    8
    >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
    >>> repeated(u, 3)
    2
    >>> repeated(u, 3)
    5
    >>> v = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
    >>> repeated(v, 3)
    2
    """
    assert k > 1
    "*** YOUR CODE HERE ***"
    def helper(t, k, count, prev):
        if k == count:
            return prev
        x = next(t)
        if x != prev:
            return helper(t, k, 1, x)
        return helper(t, k, count + 1, x) 
    return helper(t, k, 1, next(t))


# Q3: Something Different
#
# Discussion: why does differences yield n - 1 times for an iterator over n values?
# Count how many times you can subtract a previous value before the iterator ends.
# Paste one sentence here when you want it checked.


def differences(t):
    """Yield the differences between adjacent values from iterator t.

    >>> list(differences(iter([5, 2, -100, 103])))
    [-3, -102, 203]
    >>> next(differences(iter([39, 100])))
    61
    """
    "*** YOUR CODE HERE ***"
    prev = next(t)
    for x in t:
        yield x - prev
        prev = x


# Q4: Partitions
#
# A partition of positive integer n using parts up to size m is an addition
# expression of positive integers up to m, in non-decreasing order, that sums to n.
# The same split as lecture: partitions that use at least one m, then partitions
# that use only parts of size at most m - 1.
#
# Discussion: this version has no base cases for n < 0, n == 0, or m == 0.
# For each of those three, name the condition already in the code that keeps
# the call from reaching it. Paste the three sentences when you want them checked.


def partition_gen(n, m):
    """Yield the partitions of n using parts up to size m.

    >>> for partition in sorted(partition_gen(6, 4)):
    ...     print(partition)
    1 + 1 + 1 + 1 + 1 + 1
    1 + 1 + 1 + 1 + 2
    1 + 1 + 1 + 3
    1 + 1 + 2 + 2
    1 + 1 + 4
    1 + 2 + 3
    2 + 2 + 2
    2 + 4
    3 + 3
    """
    assert n > 0 and m > 0
    if n == m:
        "*** YOUR CODE HERE ***"  
        yield str(n)
    if n - m > 0:
        "*** YOUR CODE HERE ***"  
        for p in partition_gen(n - m, m):
            yield p + ' + ' + str(m)
    if m > 1:
        "*** YOUR CODE HERE ***"  
        yield from partition_gen(n, m - 1)


# Optional
#
# yield from t   is the same as:   for x in t: yield x


# Q5: Squares

def squares(total, k):
    """Yield the ways in which perfect squares greater or equal to k*k sum to total.

    Each list is in non-increasing order. Keep the control flow below.

    >>> list(squares(10, 1))  # All lists of perfect squares that sum to 10
    [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [4, 1, 1, 1, 1, 1, 1], [4, 4, 1, 1], [9, 1]]
    >>> list(squares(20, 2))  # Only use perfect squares greater or equal to 4 (2*2).
    [[4, 4, 4, 4, 4], [16, 4]]
    """
    assert total > 0 and k > 0
    if total == k * k:
        yield [total]
    elif total > k * k:
        for s in squares(total - k * k, k):
            yield s + [k * k]
        yield from squares(total, k + 1)


# Q6: Church Generator

def church_generator(f):
    """Takes in a function f and yields functions which apply f
    to their argument one more time than the previously generated
    function.

    >>> increment = lambda x: x + 1
    >>> church = church_generator(increment)
    >>> for _ in range(5):
    ...     fn = next(church)
    ...     print(fn(0))
    0
    1
    2
    3
    4
    """
    "*** YOUR CODE HERE ***"
    g = lambda x: x
    while True:
        yield g
        g = (lambda g: lambda x: f(g(x)))(g)
