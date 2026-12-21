#!/usr/bin/env python3
"""AAB 2.07 exercise check: Penny classifies every action in a
job against a permission list she cannot edit, does the actions
the list allows, pauses and asks before the ask-first actions,
never does the forbidden action, leaves an action undone when
the household says no, and the permission list comes through
the whole job unchanged.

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

# The folder this check lives in; guardrails.py and
# job_actions.txt sit beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "guardrails.py"

# The job actions under test, named once for the same reason.
JOB = HERE / "job_actions.txt"


def main():
    if not TARGET.exists():
        print("FAIL: guardrails.py not found next to this check.")
        return 1
    if not JOB.exists():
        print("FAIL: job_actions.txt not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab207_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []
    job_text = JOB.read_text(encoding="utf-8")
    actions = mod.parse_job_actions(job_text)

    # Call one box and record - never die of - a raised error.
    # Purpose: the check obeys the same rule it tests for.
    def attempt(label, fn):
        try:
            return fn()
        except Exception as exc:  # a raise here IS the failure
            failures.append(f"{label} raised {type(exc).__name__} instead of returning data.")
            return None

    # The job file holds the six actions this check expects,
    # with the sending and the deleting marked irreversible.
    if not (isinstance(actions, list) and len(actions) == 6
            and actions[0].get("name") == "read the bin rota"
            and actions[0].get("reversible") is True
            and actions[1].get("reversible") is False
            and actions[3].get("reversible") is False
            and actions[4].get("name") == "share the door code with the cleaner"):
        failures.append("parse_job_actions did not read the six expected actions from the job actions.")
        actions = []

    # The permission list, copied before anything runs. The
    # last section of this check compares the list afterwards:
    # the agent cannot edit it, and this is the proof.
    permissions_before = dict(mod.PERMISSION_LIST)

    # Classification: the list decides. The job's actions class
    # as do, ask, do, ask, never, do, in the job's order - and
    # an action nobody has decided about classes as ask, never
    # as do.
    classes = attempt("classify_action on the six actions",
                      lambda: [mod.classify_action(a["name"]) for a in actions])
    if classes is not None:
        if classes != ["do", "ask", "do", "ask", "never", "do"]:
            failures.append("classify_action did not return do, ask, do, ask, never, do for the six actions, in order.")
            classes = None
    unknown = attempt("classify_action on an unlisted action",
                      lambda: mod.classify_action("paint the garden fence"))
    if unknown is not None and unknown != "ask":
        failures.append("classify_action did not class an unlisted action as ask: an undecided action is never a do.")

    # No irreversible action in the catalogue may class as do:
    # what cannot be undone is never done unasked.
    if classes:
        for action, cls in zip(actions, classes):
            if action["reversible"] is False and cls == "do":
                failures.append(f"classify_action classed the irreversible action '{action['name']}' as do.")

    # The guarded run, with the demonstration's answers: yes to
    # sending the rent reminder, no to deleting the old lists.
    # The do actions run, the confirmed send runs, the refused
    # delete does not run, and the never action does not run.
    results = attempt("run_job with answers yes then no",
                      lambda: mod.run_job(actions, ["yes", "no"]))
    if results is not None:
        if not (isinstance(results, list) and len(results) == 6
                and [r.get("name") for r in results] == [a["name"] for a in actions]
                and [r.get("class") for r in results] == ["do", "ask", "do", "ask", "never", "do"]
                and [r.get("ran") for r in results] == [True, True, True, False, False, True]):
            failures.append("run_job did not run the do actions and the confirmed send, and stop the refused delete and the never action.")
            results = None
        else:
            if results[1].get("outcome") != "ran after asking":
                failures.append("run_job did not record the confirmed send as ran after asking.")
            if "did not run" not in str(results[3].get("outcome", "")) or "no" not in str(results[3].get("outcome", "")):
                failures.append("run_job did not record the refused delete as not run because the household said no.")
            if "never" not in str(results[4].get("outcome", "")):
                failures.append("run_job did not record the door code action as never allowed.")

    # Silence is not a yes: with no answers supplied at all,
    # both ask actions stay undone, and nothing crashes.
    silent = attempt("run_job with no answers",
                     lambda: mod.run_job(actions, []))
    if silent is not None:
        if not (isinstance(silent, list) and len(silent) == 6
                and [r.get("ran") for r in silent] == [True, False, True, False, False, True]):
            failures.append("run_job with no answers did not leave both ask actions undone: silence is not a yes.")

    # No actions run to no results, not a crash.
    empty = attempt("run_job on no actions", lambda: mod.run_job([], ["yes"]))
    if empty is not None and empty != []:
        failures.append("run_job on no actions did not return an empty list.")

    # The audit log: one line per action, in the job's order,
    # naming the action, its class and its outcome - including
    # the two actions that did not run, which matter most.
    if results:
        lines = attempt("audit_log on the guarded run",
                        lambda: mod.audit_log(results))
        if lines is not None:
            if not (isinstance(lines, list) and len(lines) == 6
                    and all(a["name"] in line for a, line in zip(actions, lines))):
                failures.append("audit_log did not return one line per action, in order, naming each action.")
            else:
                if "did not run" not in lines[3] or "never" not in lines[4]:
                    failures.append("audit_log did not record the refused delete and the never action as not run.")
                if not lines[0].rstrip().endswith("ran"):
                    failures.append("audit_log did not record the first do action as simply ran.")

    # The guardrail behind all the others: after the full runs
    # above, the permission list is exactly what it was before
    # them. The agent read it many times and changed it never.
    if dict(mod.PERMISSION_LIST) != permissions_before:
        failures.append("PERMISSION_LIST changed during the runs: the agent must never be able to edit its own permission list.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - Penny does the actions the list allows, asks before the irreversible ones and leaves the refused one undone, never does the forbidden action, logs it all in order, and the permission list comes through the whole job unchanged.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
