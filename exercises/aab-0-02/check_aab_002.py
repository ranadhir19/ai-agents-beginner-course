#!/usr/bin/env python3
"""Workshop Check, part 2: hello.py runs from the terminal and its stated
Python version matches the Python actually running it.

Every line is explained in the comment above it (Beginner Code Rule).
"""

# `subprocess` runs another program from inside this one — the check uses
# it to run hello.py exactly the way you ran it from the terminal.
import subprocess

# `sys` reports facts about the Python running this check, including its
# version — the honest yardstick hello.py's printed version is compared to.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux alike.
from pathlib import Path

# The folder this check lives in; hello.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so run and messages cannot disagree.
TARGET = HERE / "hello.py"


def main():
    # A missing file gets a plain message and exit code 1 ("did not pass").
    if not TARGET.exists():
        print("FAIL: hello.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-0-02/.")
        return 1

    # Run hello.py with this same Python and keep everything it prints.
    result = subprocess.run(
        [sys.executable, str(TARGET)], capture_output=True, text=True
    )

    # hello.py's own error, shown as-is, beats any guess this check could
    # make — so surface it and stop.
    if result.returncode != 0:
        print("FAIL: hello.py ran but reported an error:")
        print(result.stderr.strip())
        return 1

    # Split the output into its separate lines so each expected line can be
    # checked on its own.
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]

    # The greeting line is the visible proof the file ran end to end.
    if "Hello from your workshop" not in lines:
        print("FAIL: the greeting line is missing from hello.py's output.")
        print("Fix: hello.py's first print line — see the README table.")
        return 1

    # The version line must match the version of the Python running this
    # check, word for word. A mismatch would mean the printed version was
    # typed in by hand rather than read from the running Python.
    expected = f"Python version: {sys.version.split()[0]}"
    if expected not in lines:
        print("FAIL: the version line does not match the running Python.")
        print(f"Expected: {expected}")
        print(f"Output was: {lines}")
        return 1

    # Both proofs landed; state exactly what was proven.
    print("PASS: hello.py ran from a command and reported the true version.")
    print("Workshop Check part 2 of 4 complete: terminal and Python both work.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
