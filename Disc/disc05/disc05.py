"""CS 61A Spring 2026 | Discussion 5: Trees.

Source: https://lr2933.github.io/cs61a-spring-2026/disc/disc05/index.html
Worksheet: https://lr2933.github.io/cs61a-spring-2026/disc/disc05/disc05.pdf
Run tests: python3 -m doctest -v disc05.py

Work with the tree abstraction below. Do not use t[0], t == x, x in t, or list(t).
"""


def tree(label, branches=[]):
    for branch in branches:
        assert is_tree(branch), 'branches must be trees'
    return [label] + list(branches)


def label(tree):
    return tree[0]


def branches(tree):
    return tree[1:]


def is_leaf(tree):
    return not branches(tree)


def is_tree(tree):
    if type(tree) != list or len(tree) < 1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True


def print_tree(t, indent=0):
    """Print each node indented by two spaces per level. Used by Q4 doctests."""
    print('  ' * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)


# Q1: Warm Up
# t2 = tree(5, [tree(6), tree(7)])
# t1 = tree(3, [tree(4), t2])
# What value is bound to result?
# result = label(min(branches(max([t1, t2], key=label)), key=label))
# answer: 6
# max(s, key=f) returns the item x in s for which f(x) is largest.
# max([t1, t2], key=label) is t2. [t1, t2] and branches(t) are lists, so min/max are fine.


# Q2: Has Path

def has_path(t, p):
    """Return whether tree t has a path from the root with labels p.

    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> has_path(t1, [5, 6])        # This path is not from the root of t1
    False
    >>> has_path(t2, [5, 6])        # This path is from the root of t2
    True
    >>> has_path(t1, [3, 5])        # This path does not go to a leaf, but that's ok
    True
    >>> has_path(t1, [3, 5, 6])     # This path goes to a leaf
    True
    >>> has_path(t1, [3, 4, 5, 6])  # There is no path with these labels
    False
    """
    if len(p) == 1 and p[0] == label(t):  # when len(p) is 1
        return True
    elif label(t) != p[0]:
        return False
    else:
        "*** YOUR CODE HERE ***"
        bo = False
        # print("Debug: t is")
        # print_tree(t)
        # print("Debug: p is", p)
        for b in branches(t):
            # print("Debug: b is")
            # print_tree(b)
            bo = bo or has_path(b, p[1:]) 
            # print("Debug: bo is", bo)
            if bo == True:
                return bo
        return False


# Q3: Find Path
# Why does this function not need a base case that uses is_leaf?

def find_path(t, x):
    """
    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> find_path(t1, 5)
    [3, 5]
    >>> find_path(t1, 4)
    [3, 4]
    >>> find_path(t1, 6)
    [3, 5, 6]
    >>> find_path(t2, 6)
    [5, 6]
    >>> print(find_path(t1, 2))
    None
    """
    if label(t) == x:
        return [label(t)]
    for b in branches(t):
        path = find_path(b, x)
        if path:
            return [label(t)] + path
    return None


# Q4: Only Paths (Optional)

def only_paths(t, n):
    """Return a tree with only the nodes of t along paths from the root to a leaf of t for which the node labels of the path sum to n. If no paths sum to n, return None.

    >>> t = tree(3, [tree(4), tree(1, [tree(3, [tree(2)]), tree(2, [tree(1)]), tree(5), tree(3)])])
    >>> print_tree(only_paths(t, 7))
    3
      4
      1
        2
          1
        3
    >>> print_tree(only_paths(t, 9))
    3
      1
        3
          2
        5
    >>> print(only_paths(t, 3))
    None
    """
    if is_leaf(t) and label(t) == n:
        return t
    new_branches = [only_paths(b, n - label(t)) for b in branches(t)]
    # print("Debug: t is")
    # print_tree(t)
    # print(f"Debug: n is {n}")
    # print(f"Debug: new_branches is {new_branches}")
    if any(new_branches):
        return tree(label(t), [b for b in new_branches if is_tree(b)])
