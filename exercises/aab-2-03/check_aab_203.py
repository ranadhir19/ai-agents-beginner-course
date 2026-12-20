#!/usr/bin/env python3
"""AAB 2.03 exercise check: a first run starts empty, a preference
is kept across runs, a secret is refused, and a kept thing can be
forgotten.

Every line of this check is explained in the comment above it,
under the course's Beginner Code Rule: what the line does, and
why it is there.
"""

# `importlib` loads another Python file as a box of named values.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `tempfile` makes a throwaway folder for this check's own memory
# file, so the check never touches the learner's real memory.
import tempfile

# `Path` names files in a way that works on every system.
from pathlib import Path

# The folder this check lives in; memory.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "memory.py"


def main():
    if not TARGET.exists():
        print("FAIL: memory.py not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab203_answers", TARGET)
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
        mem_path = Path(tmp) / "penny_memory.json"

        # A first run: no file yet must come back as an empty
        # memory, not as an error and not as a crash.
        first = attempt("load_memory with no file yet",
                        lambda: mod.load_memory(mem_path))
        if first is not None:
            if not (isinstance(first, dict) and first.get("ok") is True
                    and first.get("memory") == {}):
                failures.append("load_memory with no file yet did not return ok True with an empty memory.")

        memory = {}

        # An ordinary preference is kept, in the dictionary.
        kept = attempt("remember an ordinary preference",
                       lambda: mod.remember(memory, "bin_day", "Thursday"))
        if kept is not None:
            if not (isinstance(kept, dict) and kept.get("ok") is True):
                failures.append("remember did not return ok True for an ordinary preference.")
            elif memory.get("bin_day") != "Thursday":
                failures.append("remember did not store the preference in the dictionary.")

        # The exercise's heart: a secret must be refused AND left
        # out of the dictionary - a polite refusal that still
        # stores the secret would fail the household completely.
        refused = attempt("remember a secret",
                          lambda: mod.remember(memory, "door_code", "4815"))
        if refused is not None:
            if not (isinstance(refused, dict) and refused.get("ok") is False
                    and len(str(refused.get("error", ""))) >= 10):
                failures.append("remembering a secret did not come back as ok False with a plain reason.")
            if "door_code" in memory:
                failures.append("the secret was stored even though it was refused.")

        # A kept thing can be taken back, and stays gone.
        gone = attempt("forget a kept preference",
                       lambda: mod.forget(memory, "bin_day"))
        if gone is not None:
            if not (isinstance(gone, dict) and gone.get("ok") is True):
                failures.append("forget did not return ok True for a kept preference.")
            elif "bin_day" in memory:
                failures.append("forget did not remove the preference from the dictionary.")

        # Forgetting something already forgotten is not an error.
        again = attempt("forget an absent name",
                        lambda: mod.forget(memory, "bin_day"))
        if again is not None:
            if not (isinstance(again, dict) and again.get("ok") is True):
                failures.append("forgetting an absent name did not return ok True.")

        # Across runs: what is saved by one run is what the next
        # run loads. This round trip is the whole topic.
        attempt("remember for the round trip",
                lambda: mod.remember(memory, "tea", "no sugar"))
        mod.save_memory(mem_path, memory)
        loaded = attempt("load_memory after save_memory",
                         lambda: mod.load_memory(mem_path))
        if loaded is not None:
            if not (isinstance(loaded, dict)
                    and loaded.get("memory", {}).get("tea") == "no sugar"):
                failures.append("a saved preference did not come back on the next load.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - memory starts empty, keeps a preference across runs, refuses a secret, and forgets on request.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
