#!/usr/bin/env python3
"""AAB 1.06 exercise check: three broken traces diagnosed by name,
each with one line of evidence from the trace itself.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values -
# the check uses it to read trace_diagnosis.py's boxes without
# running that file's doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; trace_diagnosis.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "trace_diagnosis.py"

# The expected diagnosis for each trace, in the lesson's own
# vocabulary. Trace 1 answers with no tool result behind it
# (invention), trace 2 asks the clock to do arithmetic
# (wrong-tool), trace 3 repeats one request with no done signal
# (loop).
EXPECTED = {
    "trace-1": "invention",
    "trace-2": "wrong-tool",
    "trace-3": "loop",
}

# The first line of each fixed trace. If a trace moved, a good
# diagnosis could have come from an easier record.
FIXED_FIRST_LINES = {
    "trace-1": "user: What is on the shopping list on the fridge notes?",
    "trace-2": "user: What is 18 plus 24?",
    "trace-3": "user: What is 18 plus 24?",
}


def main():
    # A missing file gets a plain message and exit code 1.
    if not TARGET.exists():
        print("FAIL: trace_diagnosis.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-06/.")
        return 1

    # Load trace_diagnosis.py as a module so its boxes can be read.
    spec = importlib.util.spec_from_file_location("aab106_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    # Collect every failure, so the learner fixes all of them in
    # one pass instead of discovering them one run at a time.
    failures = []

    # The traces themselves must be the fixed records.
    traces = dict(getattr(mod, "TRACES", []))
    for name, first in FIXED_FIRST_LINES.items():
        lines = traces.get(name) or []
        if not lines or lines[0] != first:
            failures.append(f"{name}: the fixed trace was edited - restore it.")

    # Each diagnosis must name the right family, exactly.
    diagnosis = getattr(mod, "DIAGNOSIS", {})
    for name, want in EXPECTED.items():
        got = str(diagnosis.get(name, "")).strip().lower()
        if got != want:
            failures.append(
                f"{name}: diagnosis is {got!r}, expected {want!r} "
                "from FAMILIES - re-read the trace and name where "
                "the failure lives."
            )

    # Each evidence line must be a real sentence in the learner's
    # own words: at least 20 characters, and not just the family
    # name repeated.
    evidence = getattr(mod, "EVIDENCE", {})
    for name, want in EXPECTED.items():
        text = str(evidence.get(name, "")).strip()
        if len(text) < 20 or text.lower() == want:
            failures.append(
                f"{name}: evidence line is missing or too short - "
                "write one sentence naming the exact thing in the "
                "trace that proves your diagnosis."
            )

    # Report: every failure found, or one clear PASS.
    if failures:
        print("FAIL:")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS: all three traces diagnosed by family, each with evidence.")
    print("You read the record, named where each failure lives, and proved it.")
    return 0


# The doorway: run main() only when this file is run directly, and
# hand its exit code to the terminal.
if __name__ == "__main__":
    sys.exit(main())
