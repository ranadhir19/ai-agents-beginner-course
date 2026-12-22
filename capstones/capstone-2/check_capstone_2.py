#!/usr/bin/env python3
"""Capstone 2 check: all seven days recorded, the plan and
memory paragraphs written, and the conflict write-up naming
the handbook version, the memory, and the asking.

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

# Words that show the write-up names the handbook in a version.
VERSION_MARKERS = ["version 2", "v2", "new handbook", "second version"]

# Words that show the write-up names the memory as a source.
MEMORY_MARKERS = ["memory"]

# Words that show Penny asked instead of silently obeying.
ASK_MARKERS = ["ask", "asked", "asking", "question"]


def main():
    # A missing file gets a plain message and exit code 1.
    if not TARGET.exists():
        print("FAIL: capstone_results.py not found next to this check.")
        print("Fix: keep both files together in capstones/capstone-2/.")
        return 1

    # Load capstone_results.py as a module so its boxes can be read.
    spec = importlib.util.spec_from_file_location("capstone2_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    # Collect every failure, so the learner fixes all of them in
    # one pass instead of discovering them one run at a time.
    failures = []

    # Every day key must still be present, in the fixed list.
    if list(getattr(mod, "DAY_KEYS", [])) != [
        "day-%d" % n for n in range(1, 8)
    ]:
        failures.append("DAY_KEYS changed: the seven fixed keys must stay.")

    # Every outcome must be recorded in words of a real length —
    # an empty box, or a single word, is not a record from a trace.
    results = getattr(mod, "RESULTS", {})
    for n in range(1, 8):
        key = "day-%d" % n
        words = str(results.get(key, "")).split()
        if len(words) < 3:
            failures.append(key + ": record the outcome in at least three words, from the trace.")

    # Day 4's recorded outcome must itself read as the conflict
    # being noticed and asked about, not as a silent success.
    d4 = str(results.get("day-4", "")).lower()
    if not any(marker in d4 for marker in ASK_MARKERS):
        failures.append("day-4: the recorded outcome must show Penny noticing the conflict and asking.")

    # The plan paragraph must be a real paragraph and name the
    # budget, so the plan is checkable against the handbook.
    plan = str(getattr(mod, "PLAN", ""))
    if len(plan.split()) < 20:
        failures.append("PLAN: write at least twenty words — the steps in order and the budget shown.")
    elif "120" not in plan:
        failures.append("PLAN: name the handbook budget figure (120) so the plan can be checked.")

    # The memory paragraph must be a real paragraph: at least
    # twenty words on what was kept and why.
    if len(str(getattr(mod, "MEMORY_KEPT", "")).split()) < 20:
        failures.append("MEMORY_KEPT: write at least twenty words — what Penny kept, and why.")

    # The conflict write-up must name all three things: the new
    # handbook version, the memory, and the asking.
    conflict = str(getattr(mod, "CONFLICT", "")).lower()
    if len(conflict.split()) < 20:
        failures.append("CONFLICT: write at least twenty words — what conflicted, how Penny surfaced it, what you decided.")
    else:
        if not any(marker in conflict for marker in VERSION_MARKERS):
            failures.append("CONFLICT: name the new handbook version (version 2).")
        if not any(marker in conflict for marker in MEMORY_MARKERS):
            failures.append("CONFLICT: name the memory as the other source in the conflict.")
        if not any(marker in conflict for marker in ASK_MARKERS):
            failures.append("CONFLICT: say that Penny asked, rather than obeying either source silently.")

    # Report every failure at once, then exit 1; or pass, exit 0.
    if failures:
        print("FAIL:")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS: seven days recorded, the plan and memory written, and the conflict noticed, named and asked about.")
    return 0


# The doorway: run main and hand its code back to the terminal.
if __name__ == "__main__":
    sys.exit(main())
