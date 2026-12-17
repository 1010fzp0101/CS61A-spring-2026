"""Discussion 10: Interpreters
https://lr2933.github.io/cs61a-spring-2026/disc/disc10/index.html

Programming questions only. Q3 is Python. Q4 and Q5 are in disc10.scm.

From this directory:

    python3 run_tests.py 3
    python3 run_tests.py 4
    python3 run_tests.py 5
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Proj" / "scheme"))
from link import Link, nil


# Q3: Print Evaluated Expressions
def print_evals(expr):
    """Print the expressions that are evaluated while evaluating expr.

    expr: a Scheme expression containing only (, ), +, *, and numbers.

    >>> nested_expr = Link('+', Link(Link('*', Link(3, Link(4, nil))), Link(5, nil)))
    >>> print_evals(nested_expr)
    (+ (* 3 4) 5)
    +
    (* 3 4)
    *
    3
    4
    5
    >>> print_evals(Link('*', Link(6, Link(7, Link(nested_expr, Link(8, nil))))))
    (* 6 7 (+ (* 3 4) 5) 8)
    *
    6
    7
    (+ (* 3 4) 5)
    +
    (* 3 4)
    *
    3
    4
    5
    8
    """
    if not isinstance(expr, Link):
        "*** YOUR CODE HERE ***"
        print(expr)
    else:
        "*** YOUR CODE HERE ***"
        print(expr)
        while expr:
            print_evals(expr.first)
            expr = expr.rest
