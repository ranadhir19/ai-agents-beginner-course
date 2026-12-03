#!/usr/bin/env python3
"""Workshop Check, part 1: run hello_name.py and verify the greeting.

Every line of this check is explained in the comment above it, under the
course's Beginner Code Rule: what the line does, and why it is there.
"""

# `import` brings in a tool Python already owns. `subprocess` runs another
# program from inside this one — without it, this check could not run your
# greeting file and read what it printed.
import subprocess

# `sys` talks to the Python tool itself. This check uses it twice: to learn
# the exact name of the running Python (so the greeting runs under the same
# Python as the check) and to report PASS or FAIL to the terminal.
import sys

# `Path` is a way of naming a file or folder that works the same on Windows,
# Mac and Linux. Without it, this check would need three different spellings
# for the same folder, one per operating system.
from pathlib import Path

# This line finds the folder this check file lives in. The greeting file
# sits in the same folder, so the check can find it wherever you cloned the
# course — without it, the check would only work on one person's machine.
HERE = Path(__file__).resolve().parent

# This line names the greeting file to test. Keeping the name in one place
# means the messages below can never disagree with the file actually run.
TARGET = HERE / "hello_name.py"


def main():
    # If the greeting file is missing, say so plainly and stop. Exit code 1
    # is how a program tells the terminal "this did not pass" — the lesson's
    # terminal section shows where that number appears.
    if not TARGET.exists():
        print("FAIL: hello_name.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-0-01/.")
        return 1

    # Run the greeting file with the same Python that is running this check,
    # and capture (keep hold of) everything it prints. `text=True` asks for
    # the output as readable words rather than raw bytes.
    result = subprocess.run(
        [sys.executable, str(TARGET)], capture_output=True, text=True
    )

    # If the greeting file itself had an error, show that error instead of
    # guessing. A check that hides the real error teaches nothing.
    if result.returncode != 0:
        print("FAIL: hello_name.py ran but reported an error:")
        print(result.stderr.strip())
        return 1

    # `strip()` removes stray spaces and the invisible line-ending so the
    # comparisons below judge the greeting itself, nothing else.
    output = result.stdout.strip()

    # An empty greeting means the print line is gone or broken — name that
    # fix directly.
    if not output:
        print("FAIL: hello_name.py printed nothing.")
        print("Fix: the file needs its one print line — see the README table.")
        return 1

    # The placeholder still being there means step 4 of the README (change
    # the name, then save) has not landed in the saved file yet.
    if "REPLACE-WITH-YOUR-NAME" in output:
        print("FAIL: the greeting still shows the placeholder name.")
        print("Fix: replace REPLACE-WITH-YOUR-NAME with your name, save, rerun.")
        return 1

    # Reaching this line means every test above passed, so say exactly what
    # was proven — no more, no less.
    print(f"PASS: your greeting ran and printed: {output}")
    print("Workshop Check part 1 of 4 complete: editor, file and Run all work.")
    return 0


# This is the standard Python doorway: when you run this file directly, the
# lines inside run; when another file imports this one, they do not. The
# check uses it so `main()` above stays reusable and testable.
if __name__ == "__main__":
    sys.exit(main())
