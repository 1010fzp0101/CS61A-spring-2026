#!/usr/bin/env python3
"""Run Discussion 10 programming questions one at a time.

From this directory:

    python3 run_tests.py 3     # Q3 Print Evaluated Expressions
    python3 run_tests.py 4     # Q4 Slice It!
    python3 run_tests.py 5     # Q5 Reverse
    python3 run_tests.py       # Q3, then Q4, then Q5
"""

import doctest
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SCHEME_CANDIDATES = (
    REPO / "HW" / "hw07" / "scheme",
    REPO / "HW" / "hw08" / "scheme",
    REPO / "Lab" / "lab08" / "scheme",
)
QUESTIONS = ("3", "4", "5")
SCHEME_QUESTIONS = {"4", "5"}

sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "Proj" / "scheme"))

from disc10 import print_evals  # noqa: E402
from link import Link  # noqa: E402
import disc10  # noqa: E402


def find_scheme():
    for path in SCHEME_CANDIDATES:
        if path.is_file():
            return path
    raise SystemExit(
        "Could not find the CS 61A scheme interpreter.\n"
        "Expected HW/hw07/scheme, HW/hw08/scheme, or Lab/lab08/scheme."
    )


def section_for(path, question):
    """Return the ;;; Qn section, from its heading through the line before the next."""
    lines = path.read_text().splitlines(keepends=True)
    start = None
    for i, line in enumerate(lines):
        if re.match(rf";;; Q{question}(?::|\s|$)", line):
            start = i
            break
    if start is None:
        raise SystemExit(f"No ;;; Q{question} section in {path.name}")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r";;; Q\d", lines[j]):
            end = j
            break
    return "".join(lines[start:end])


def check(name, got, expected):
    if got != expected:
        print(f"Q check failed: {name}")
        print(f"  expected: {expected}")
        print(f"  got:      {got}")
        return False
    return True


def printed(expr):
    from io import StringIO
    from contextlib import redirect_stdout

    buffer = StringIO()
    with redirect_stdout(buffer):
        print_evals(expr)
    return buffer.getvalue().splitlines()


def run_q3():
    failures, _tests = doctest.testmod(disc10, verbose=False)
    nested = Link("+", Link(1, Link(2)))
    times = Link("*", Link(nested, Link(3)))
    cases = [
        (3, ["3"]),
        ("+", ["+"]),
        (Link("+", Link(1, Link(2))), ["(+ 1 2)", "+", "1", "2"]),
        (times, ["(* (+ 1 2) 3)", "*", "(+ 1 2)", "+", "1", "2", "3"]),
    ]
    ok = failures == 0
    for expr, expected in cases:
        ok = check(repr(expr), printed(expr), expected) and ok
    if ok:
        print(f"Q3: doctest passed, {len(cases)} extra cases passed")
    else:
        print(f"Q3: {failures} doctest failure(s)")
    return 0 if ok else 1


def run_scheme(question):
    scheme = find_scheme()
    source = section_for(HERE / "disc10.scm", question)
    source += "\n" + section_for(HERE / "tests.scm", question)
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".scm", dir=HERE, delete=False
    ) as combined:
        combined.write(source)
        combined_path = Path(combined.name)
    try:
        result = subprocess.run(
            [sys.executable, str(scheme), str(combined_path)],
            text=True,
            capture_output=True,
        )
    finally:
        combined_path.unlink(missing_ok=True)

    output = result.stdout + result.stderr
    lines = output.splitlines()
    passes = [line for line in lines if line.rstrip().endswith(", success")]
    failed = any(line.startswith("Test failed:") for line in lines)
    errored = any(line.startswith("Error:") for line in lines)
    summary = f"Q{question}: {len(passes)} passed"
    if result.returncode != 0 or failed or errored or not passes:
        print(output, end="" if output.endswith("\n") else "\n")
        print(
            summary
            + (", with failures" if failed or errored else "")
            + f" (interpreter exit {result.returncode})"
        )
        return 1
    print(summary)
    return 0


def run_question(question):
    if question == "3":
        return run_q3()
    if question in SCHEME_QUESTIONS:
        return run_scheme(question)
    raise SystemExit(f"Unknown question {question}")


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in QUESTIONS):
        raise SystemExit("Usage: python3 run_tests.py [3|4|5]")
    questions = (sys.argv[1],) if len(sys.argv) == 2 else QUESTIONS
    status = 0
    for question in questions:
        if run_question(question) != 0:
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
