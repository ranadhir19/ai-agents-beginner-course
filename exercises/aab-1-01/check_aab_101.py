#!/usr/bin/env python3
"""AAB 1.01 exercise check: greet.py asks a name and greets it three
different ways, and handles an empty name honestly.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `subprocess` runs another program from inside this one — the check
# uses it to run greet.py exactly as you run it, and to type a test
# name into it so the run needs no human at the keyboard.
import subprocess

# `sys` reports facts about the Python running this check and carries
# the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; greet.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so run and messages cannot disagree.
TARGET = HERE / "greet.py"

# The fictional test name the check types in. It is invented for this
# check, so a greeting line counts only if it speaks to this name.
TEST_NAME = "Maya"


def run_greet(typed):
    # Run greet.py with this same Python, feed it `typed` as the typed
    # answer (the newline is the Enter key), and keep what it prints.
    return subprocess.run(
        [sys.executable, str(TARGET)],
        input=typed + "\n",
        capture_output=True,
        text=True,
    )


def main():
    # A missing file gets a plain message and exit code 1 (did not pass).
    if not TARGET.exists():
        print("FAIL: greet.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-01/.")
        return 1

    # First run: a real name is typed.
    result = run_greet(TEST_NAME)

    # greet.py's own error, shown as-is, beats any guess this check
    # could make — so surface it and stop.
    if result.returncode != 0:
        print("FAIL: greet.py ran but reported an error:")
        print(result.stderr.strip())
        return 1

    # Split the output into non-empty lines. The question printed by
    # `input` has no line ending of its own, so in captured output it
    # shares its line with the first greeting — that line still counts
    # as a greeting line, because it speaks to the test name.
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    greeting_lines = [line for line in lines if TEST_NAME in line]

    # A placeholder still printing means the replacement step of the
    # README has not landed in the saved file yet.
    if any("REPLACE-WITH-GREETING" in line for line in lines):
        print("FAIL: a placeholder greeting is still in greet.py.")
        print("Fix: replace all three REPLACE-WITH-GREETING lines with")
        print("greetings of your own, save the file, and run this check again.")
        return 1

    # Three greetings are the exercise's promise: fewer means the list
    # or the loop is not doing its job yet.
    if len(greeting_lines) < 3:
        print("FAIL: fewer than three greeting lines speak to the typed name.")
        print(f"Output was: {lines}")
        print("Fix: greet.py's list needs three greetings and its loop")
        print("must print one greeting per list item.")
        return 1

    # Three different ways means three different lines: duplicates would
    # pass a count test while failing the exercise's actual point.
    if len(set(greeting_lines[:3])) != 3:
        print("FAIL: the first three greetings are not all different.")
        print(f"Output was: {greeting_lines[:3]}")
        print("Fix: give each list item its own wording.")
        return 1

    # The count line must report the true count, read from the list:
    # the words "That was 3" appear only if len() did the counting.
    if not any(line.startswith("That was 3") for line in lines):
        print("FAIL: the count line does not report three greetings.")
        print(f"Output was: {lines}")
        print("Fix: keep greet.py's final print line — it counts the list.")
        return 1

    # Second run: no name typed. The honest response is the reminder
    # line, not three greetings addressed to nobody.
    empty = run_greet("")
    if empty.returncode != 0 or "No name was typed" not in empty.stdout:
        print("FAIL: an empty name was not handled with the reminder line.")
        print(f"Output was: {empty.stdout.strip()}")
        print("Fix: keep greet.py's if/else guard around the greetings.")
        return 1

    # Every proof landed; state exactly what was proven.
    print("PASS: greet.py asked a name, greeted it three different ways,")
    print("counted them from the list, and handled an empty name honestly.")
    print("AAB 1.01 exercise complete: printing, variables, a list, a loop,")
    print("a decision and a function — the Python this course uses.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
