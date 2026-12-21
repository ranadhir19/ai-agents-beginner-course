#!/usr/bin/env python3
"""AAB 2.05 exercise check: the weekly shop is broken into
ordered steps, a step that cannot be done is surfaced by the
plan check before any action is taken, a clean plan ticks off
step by step, and a failed step can be re-planned.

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

# The folder this check lives in; planning.py and shop_notes.txt
# sit beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "planning.py"

# The shop notes under test, named once for the same reason.
NOTES = HERE / "shop_notes.txt"


def main():
    if not TARGET.exists():
        print("FAIL: planning.py not found next to this check.")
        return 1
    if not NOTES.exists():
        print("FAIL: shop_notes.txt not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab205_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []
    notes_text = NOTES.read_text(encoding="utf-8")
    items = mod.parse_shop_notes(notes_text)

    # Call one box and record - never die of - a raised error.
    # Purpose: the check obeys the same rule it tests for.
    def attempt(label, fn):
        try:
            return fn()
        except Exception as exc:  # a raise here IS the failure
            failures.append(f"{label} raised {type(exc).__name__} instead of returning data.")
            return None

    # The notes hold the six items this check expects.
    if not (isinstance(items, list) and len(items) == 6
            and items[0].get("item") == "milk"
            and items[5].get("item") == "fresh lobster"
            and items[5].get("needs") == "aquarium"):
        failures.append("parse_shop_notes did not read the six expected items from the shop notes.")
        items = []

    # The job is broken into ordered steps, none of them done.
    plan = attempt("build_plan on the shop items",
                   lambda: mod.build_plan(items))
    if plan is not None:
        if not (isinstance(plan, list) and len(plan) == 6):
            failures.append("build_plan did not return six steps for the six shop items.")
            plan = None
        else:
            for index, step in enumerate(plan):
                if not (isinstance(step, dict)
                        and step.get("step") == index + 1
                        and step.get("item") == items[index]["item"]
                        and step.get("cost") == items[index]["cost"]
                        and step.get("needs") == items[index]["needs"]
                        and step.get("done") is False):
                    failures.append("build_plan's steps were not numbered from 1 in notes order, each carrying its item, cost and need, starting not done.")
                    break

    # An empty job plans to an empty plan, not a crash.
    empty = attempt("build_plan on no items", lambda: mod.build_plan([]))
    if empty is not None and empty != []:
        failures.append("build_plan on no items did not return an empty plan.")

    # The exercise's heart: the plan check must surface the
    # impossible step BEFORE any action is taken. Nothing has
    # been ticked off yet at this point in the check - the plan
    # is still only paper, and the failure must already be named.
    if plan:
        checked = attempt("check_plan on the notes plan",
                          lambda: mod.check_plan(plan))
        if checked is not None:
            if not (isinstance(checked, dict) and checked.get("ok") is False
                    and isinstance(checked.get("problems"), list)):
                failures.append("check_plan did not return ok False with problems for a plan holding an impossible step.")
            else:
                joined = " ".join(str(p) for p in checked["problems"])
                if "lobster" not in joined or "6" not in joined:
                    failures.append("check_plan's problems did not name the impossible step (step 6, the fresh lobster).")
                if any(step.get("done") for step in plan):
                    failures.append("a step was ticked off before the plan check surfaced the problem.")

    # A plan with the impossible step left out checks out clean.
    if items:
        clean_items = [item for item in items if item["needs"] in mod.AVAILABLE_RESOURCES]
        clean_plan = attempt("build_plan on the possible items",
                             lambda: mod.build_plan(clean_items))
        if clean_plan:
            clean = attempt("check_plan on a possible plan",
                            lambda: mod.check_plan(clean_plan))
            if clean is not None:
                if not (isinstance(clean, dict) and clean.get("ok") is True
                        and clean.get("problems") == []):
                    failures.append("check_plan did not pass a plan whose steps can all be done within the budget.")

    # The money is part of the plan: a plan whose running total
    # passes the budget must be flagged at the step where the
    # money runs out.
    pricey = attempt("build_plan on an over-budget job",
                     lambda: mod.build_plan([
                         {"item": "rice", "cost": 25, "needs": "cupboard"},
                         {"item": "oil", "cost": 25, "needs": "cupboard"},
                     ]))
    if pricey:
        over = attempt("check_plan on an over-budget plan",
                       lambda: mod.check_plan(pricey))
        if over is not None:
            if not (isinstance(over, dict) and over.get("ok") is False
                    and any("2" in str(p) and "oil" in str(p) for p in over.get("problems", []))):
                failures.append("check_plan did not flag the step where the running total passes the budget.")

    # Steps tick off one at a time, and only real steps tick.
    if plan:
        ticked = attempt("tick_off step 1", lambda: mod.tick_off(plan, 1))
        if ticked is not None:
            if not (isinstance(ticked, dict) and ticked.get("ok") is True
                    and plan[0].get("done") is True
                    and plan[1].get("done") is False):
                failures.append("tick_off did not mark exactly step 1 as done.")
        missing = attempt("tick_off a step that is not there",
                          lambda: mod.tick_off(plan, 99))
        if missing is not None:
            if not (isinstance(missing, dict) and missing.get("ok") is False):
                failures.append("tick_off on a missing step number did not return ok False.")

    # A failed step is re-planned on paper: it leaves the plan,
    # the replacement takes the last place, the steps renumber,
    # the ticks already earned survive - and the plan that was
    # handed over is not changed behind the household's back.
    if plan:
        before = [step["item"] for step in plan]
        fixed = attempt("replan the impossible step",
                        lambda: mod.replan(plan, 6, {"item": "tinned tomatoes", "cost": 2, "needs": "cupboard"}))
        if fixed is not None:
            if not (isinstance(fixed, dict) and fixed.get("ok") is True
                    and isinstance(fixed.get("plan"), list)):
                failures.append("replan did not return ok True with a new plan for the impossible step.")
            else:
                new_plan = fixed["plan"]
                names = [step.get("item") for step in new_plan]
                if "fresh lobster" in names or names[-1:] != ["tinned tomatoes"]:
                    failures.append("replan did not remove the failed step and put the replacement last.")
                elif [step.get("step") for step in new_plan] != list(range(1, len(new_plan) + 1)):
                    failures.append("replan did not renumber the new plan's steps from 1.")
                elif new_plan[0].get("done") is not True:
                    failures.append("replan lost a tick the household had already earned.")
                elif [step["item"] for step in plan] != before:
                    failures.append("replan changed the plan it was handed instead of returning a new one.")
                else:
                    rechecked = attempt("check_plan on the re-planned shop",
                                        lambda: mod.check_plan(new_plan))
                    if rechecked is not None and rechecked.get("ok") is not True:
                        failures.append("the re-planned shop did not pass the plan check.")
        absent = attempt("replan a step that is not there",
                         lambda: mod.replan(plan, 99, None))
        if absent is not None:
            if not (isinstance(absent, dict) and absent.get("ok") is False):
                failures.append("replan on a missing step number did not return ok False.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - the shop is broken into ordered steps, the impossible step is surfaced by the plan check before any action is taken, steps tick off one at a time, and a failed step is re-planned on paper.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
