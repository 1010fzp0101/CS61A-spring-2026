#!/usr/bin/env python3
"""Run disc09.scm against tests.scm with the CS 61A Scheme interpreter.

From this directory:

    python3 run_tests.py       # Q1 through Q5, each loaded alone
    python3 run_tests.py 1     # Q1 Perfect Fit
    python3 run_tests.py 2     # Q2 Nested Lists
    python3 run_tests.py 3     # Q3 Remove
    python3 run_tests.py 4     # Q4 Pair Up
    python3 run_tests.py 5     # Q5 Increasing Rope

Q6 is a written question and has no expect tests.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SCHEME_CANDIDATES = (
    REPO / "HW" / "hw07" / "scheme",
    REPO / "Lab" / "lab08" / "scheme",
)
QUESTIONS = ("1", "2", "3", "4", "5")


def find_scheme():
    for path in SCHEME_CANDIDATES:
        if path.is_file():
            return path
    raise SystemExit(
        "Could not find the CS 61A scheme interpreter.\n"
        "Expected HW/hw07/scheme or Lab/lab08/scheme."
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


def run_question(scheme, question):
    source = section_for(HERE / "disc09.scm", question)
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


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in QUESTIONS):
        raise SystemExit("Usage: python3 run_tests.py [1|2|3|4|5]")
    questions = (sys.argv[1],) if len(sys.argv) == 2 else QUESTIONS
    scheme = find_scheme()
    status = 0
    for question in questions:
        if run_question(scheme, question) != 0:
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
