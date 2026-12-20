#!/usr/bin/env python3
"""AAB 2.02 exercise check: a missing file and a refusing API are
survived politely, as data, and leave a trace.

Every line of this check is explained in the comment above it,
under the course's Beginner Code Rule: what the line does, and
why it is there.
"""

# `importlib` loads another Python file as a box of named values.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `tempfile` makes a throwaway folder for this check's own notes
# file, so the check never touches the learner's real notes.
import tempfile

# `Path` names files in a way that works on every system.
from pathlib import Path

# The folder this check lives in; files_real.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "files_real.py"


def main():
    if not TARGET.exists():
        print("FAIL: files_real.py not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab202_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []

    # Call one box and record - never die of - a raised error.
    # Purpose: the check obeys the same rule it tests for.
    def attempt(label, fn):
        try:
            return fn()
        except Exception as exc:  # a raise here IS the failure
            failures.append(f"{label} raised {type(exc).__name__} instead of returning data.")
            return None

    with tempfile.TemporaryDirectory() as tmp:
        present = Path(tmp) / "notes.txt"
        present.write_text("Bin out Thursday.\nMilk is low.\n", encoding="utf-8")
        missing = Path(tmp) / "no_such_notes.txt"

        # A file that exists comes back whole, lines cleaned.
        got = attempt("read_notes on an existing file",
                      lambda: mod.read_notes(present))
        if got is not None:
            if not (isinstance(got, dict) and got.get("ok") is True):
                failures.append("read_notes on an existing file did not return ok True.")
            elif got.get("lines") != ["Bin out Thursday.", "Milk is low."]:
                failures.append("read_notes did not return the file's lines without newlines.")

        # The exercise's heart: a file that is NOT there must come
        # back as a polite error result naming the file, not a crash.
        gone = attempt("read_notes on a missing file",
                       lambda: mod.read_notes(missing))
        if gone is not None:
            if not (isinstance(gone, dict) and gone.get("ok") is False):
                failures.append("read_notes on a missing file did not return ok False.")
            elif "no_such_notes.txt" not in str(gone.get("error", "")):
                failures.append("the missing-file error does not name the file that was not found.")
            elif len(str(gone.get("error", ""))) < 10:
                failures.append("the missing-file error is too short to be polite or plain.")

    # The API side: three rehearsed answers from the other side.
    good = attempt("check_api on a working fetch",
                   lambda: mod.check_api(lambda: {"fact": "Bins on Thursday."}))
    if good is not None:
        if not (isinstance(good, dict) and good.get("ok") is True
                and good.get("answer") == {"fact": "Bins on Thursday."}):
            failures.append("check_api did not pass a good answer through as ok True with the answer.")

    def slow_fetch():
        raise TimeoutError("timed out")

    slow = attempt("check_api on a timing-out fetch",
                   lambda: mod.check_api(slow_fetch))
    if slow is not None:
        if not (isinstance(slow, dict) and slow.get("ok") is False
                and len(str(slow.get("error", ""))) >= 10):
            failures.append("a timing-out fetch did not come back as ok False with a plain error sentence.")

    refused = attempt("check_api on a refusing fetch",
                      lambda: mod.check_api(lambda: None))
    if refused is not None:
        if not (isinstance(refused, dict) and refused.get("ok") is False
                and len(str(refused.get("error", ""))) >= 10):
            failures.append("a refusing fetch (None) did not come back as ok False with a plain error sentence.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - a missing file and a failed API both come back as polite data, never a crash.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
