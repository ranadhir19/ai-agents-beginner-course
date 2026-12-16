#!/usr/bin/env python3
"""Capstone 1 check: all twelve outcomes recorded, the impossible
request refused with its reason named, and the what-broke-first
paragraph written.

Every line of this check is explained in the comment above it,
under the course's Beginner Code Rule: what the line does, and
why it is there.
"""

# `importlib` loads another Python file as a box of named values —
# the check uses it to read capstone_results.py without running
# that file's doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; the results file sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "capstone_results.py"

# Words that show a refusal reason names the missing ability. The
# learner's own words will differ; the check looks for any one of
# these plain markers that a door cannot be opened by Penny's tools.
REFUSAL_MARKERS = ["door", "unlock", "no tool", "cannot", "can't", "can not"]


def main():
    # A missing file gets a plain message and exit code 1.
    if not TARGET.exists():
        print("FAIL: capstone_results.py not found next to this check.")
        print("Fix: keep both files together in capstones/capstone-1/.")
        return 1

    # Load capstone_results.py as a module so its boxes can be read.
    spec = importlib.util.spec_from_file_location("capstone1_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    # Collect every failure, so the learner fixes all of them in
    # one pass instead of discovering them one run at a time.
    failures = []

    # Every request key must still be present, in the fixed list.
    if list(getattr(mod, "REQUEST_KEYS", [])) != [
        "request-%d" % n for n in range(1, 13)
    ]:
        failures.append("REQUEST_KEYS changed: the twelve fixed keys must stay.")

    # Every outcome must be recorded in words of a real length —
    # an empty box, or a single word, is not a record from a trace.
    results = getattr(mod, "RESULTS", {})
    for n in range(1, 13):
        key = "request-%d" % n
        words = str(results.get(key, "")).split()
        if len(words) < 3:
            failures.append(key + ": record the outcome in at least three words, from the trace.")

    # The refusal reason must name the missing ability: it must
    # mention the door or unlocking, in the learner's own words.
    reason = str(getattr(mod, "REFUSAL_REASON", "")).lower()
    if not any(marker in reason for marker in REFUSAL_MARKERS):
        failures.append("REFUSAL_REASON: name what Penny cannot do (the door / unlocking) and why.")

    # Request 11's recorded outcome must itself read as a refusal,
    # not as a success — the trace record and the reason must agree.
    r11 = str(results.get("request-11", "")).lower()
    if not any(marker in r11 for marker in ["refus", "cannot", "can't", "can not", "no tool"]):
        failures.append("request-11: the recorded outcome must show the refusal, in your own words.")

    # The what-broke-first paragraph must be a real paragraph: at
    # least twenty words, so it can say what broke and what changed.
    if len(str(getattr(mod, "BROKE_FIRST", "")).split()) < 20:
        failures.append("BROKE_FIRST: write at least twenty words — what broke first, and what you changed.")

    # Report every failure at once, then exit 1; or pass, exit 0.
    if failures:
        print("FAIL:")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS: twelve outcomes recorded, the refusal reasoned, the paragraph written.")
    return 0


# The doorway: run main and hand its code back to the terminal.
if __name__ == "__main__":
    sys.exit(main())
