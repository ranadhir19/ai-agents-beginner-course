#!/usr/bin/env python3
"""Workshop Check, part 3: the requirements file names the starter set,
this check is running inside a virtual environment, and every starter
library is installed and importable there.

Every line is explained in the comment above it (Beginner Code Rule).
"""

# `metadata` asks the installer's records what version of a library is
# present — the same honest source print_versions.py uses.
from importlib import metadata

# `sys` reports where the Python running this check lives. A virtual
# environment's Python lives inside the project's .venv folder, which is
# how this check can tell whether you activated the environment.
import sys

# `Path` names files the same way on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; requirements.txt sits beside it.
HERE = Path(__file__).resolve().parent

# The starter set, named once. The requirements file must name exactly
# these — no more, no fewer — so the course environment is the same for
# every learner.
EXPECTED = {"requests", "httpx", "python-dotenv"}


def main():
    # Read the requirements file. One library per line; the version part
    # after the name (the >= and the number) is pip's concern, so this
    # check compares names only.
    req_file = HERE / "requirements.txt"
    if not req_file.exists():
        print("FAIL: requirements.txt not found next to this check.")
        return 1
    names = set()
    for line in req_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            names.add(line.split(">=")[0].split("==")[0].strip())

    # A recipe that names the wrong set builds the wrong environment —
    # report the difference in both directions so the fix is obvious.
    if names != EXPECTED:
        print("FAIL: requirements.txt does not name the starter set.")
        print(f"Expected: {sorted(EXPECTED)}")
        print(f"Found:    {sorted(names)}")
        return 1

    # sys.prefix is the folder the running Python belongs to. Inside a
    # virtual environment that folder is the project's .venv; outside, it
    # is the system Python's home. Checking it makes "forgot to activate"
    # a named, fixable failure instead of a mystery later.
    if Path(sys.prefix).name != ".venv":
        print("FAIL: this check is not running inside the course environment.")
        print("Fix: activate it, then run this check again.")
        print("Windows:        .venv\\Scripts\\activate")
        print("Mac or Linux:   source .venv/bin/activate")
        return 1

    # Each starter library must actually be installed in this environment:
    # ask the installer records for its version, and treat "not found" as
    # the failure it is rather than letting it crash the check.
    for name in sorted(EXPECTED):
        try:
            version = metadata.version(name)
        except metadata.PackageNotFoundError:
            print(f"FAIL: {name} is not installed in this environment.")
            print("Fix: python -m pip install -r exercises/aab-0-03/requirements.txt")
            return 1
        print(f"found: {name} {version}")

    # Recipe right, environment active, libraries present: say so.
    print("PASS: the course environment is built and the starter set is in.")
    print("Workshop Check part 3 of 4 complete: one project, one environment.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
