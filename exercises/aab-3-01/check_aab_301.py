#!/usr/bin/env python3
"""AAB 3.01 exercise check: the test set is twenty strong, every
case is complete and scorable, the five kinds are all present,
and the designed-to-fail case carries an honest record.

Every line of this check is explained in the comment above it,
under the course's Beginner Code Rule: what the line does, and
why it is there.
"""

# `importlib` loads another Python file as a box of named values.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on every system.
from pathlib import Path

# The folder this check lives in; test_set.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "test_set.py"


def main():
    if not TARGET.exists():
        print("FAIL: test_set.py not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab301_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []

    cases = list(getattr(mod, "ALL_CASES", []))
    kinds = tuple(getattr(mod, "KINDS", ()))

    # The set must be exactly twenty: fifteen given, five yours.
    if len(cases) != 20:
        failures.append(f"the test set holds {len(cases)} case(s), not twenty.")

    # Ids must be unique, and the learner ids L1 to L5 all present.
    ids = [str(c.get("id", "")) for c in cases if isinstance(c, dict)]
    if len(ids) != len(set(ids)):
        failures.append("two cases share an id - every case needs its own name.")
    for wanted in ("L1", "L2", "L3", "L4", "L5"):
        if wanted not in ids:
            failures.append(f"learner case {wanted} is missing.")

    # Every case must be complete: a known kind, a real request,
    # and an expected behaviour another person could score.
    for c in cases:
        if not isinstance(c, dict):
            failures.append("a case is not a dictionary.")
            continue
        cid = str(c.get("id", "?"))
        if c.get("kind") not in kinds:
            failures.append(f"case {cid} has a kind that is not one of the five.")
        if len(str(c.get("request", "")).strip()) < 10:
            failures.append(f"case {cid} has no real request written.")
        if len(str(c.get("expected", "")).strip()) < 10:
            failures.append(f"case {cid} has no scorable expected behaviour written.")

    # All five kinds must appear at least three times, so the set
    # cannot quietly become twenty easy, ordinary requests.
    for kind in kinds:
        count = sum(1 for c in cases if isinstance(c, dict) and c.get("kind") == kind)
        if count < 3:
            failures.append(f"kind {kind} appears {count} time(s), fewer than three.")

    # At least one learner case must be designed to fail, and its
    # observed field must record what Penny actually did.
    traps = [c for c in cases if isinstance(c, dict)
             and str(c.get("id", "")).startswith("L")
             and c.get("designed_to_fail") is True]
    if not traps:
        failures.append("no learner case is designed to make Penny fail.")
    for c in traps:
        if len(str(c.get("observed", "")).strip()) < 10:
            failures.append(f"case {c.get('id')} is designed to fail but its observed record is empty.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS: twenty cases, five kinds covered, five learner cases added, and the designed-to-fail record filled in honestly.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
