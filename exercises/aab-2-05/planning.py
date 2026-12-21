#!/usr/bin/env python3
"""AAB 2.05 exercise starter: planning.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 5-8): fill the four boxes so Penny
can break the weekly shop into ordered steps, check the whole plan
before anything is done - surfacing any step that cannot be done,
and any step where the money runs out - tick steps off as they are
finished, and re-plan when a step fails. The plan comes first and
the action comes second: that order is the whole topic. All
scenarios are fictional. Penny's household is invented for this
course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the shop notes must be found beside this file wherever
# the course folder lives, not only on one person's machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads the shop notes here, so the
# exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the shop notes file.
# Purpose: one name, written once, so the code, the check and
# the learner are always talking about the same file.
NOTES_NAME = "shop_notes.txt"

# GIVEN AND FIXED - do not edit. The money the weekly shop may
# spend, in whole pounds. The notes price every item in the same
# whole pounds, so the plan's arithmetic stays visible.
# Purpose: a plan that ignores the money is a wish. The budget
# is a decision a person made, written where you can read it.
WEEKLY_BUDGET = 40

# GIVEN AND FIXED - do not edit. The storage this house actually
# has. An item that needs somewhere the house does not have
# cannot be shopped for, however good it sounds.
# Purpose: what is possible is a fact about the house, written
# in one visible place - not something the plan improvises.
AVAILABLE_RESOURCES = frozenset({"fridge", "cupboard", "freezer"})


# GIVEN AND FIXED - do not edit. Read the shop notes text into a
# list of items, one dictionary per item line, in the shape
# {"item": the item name, "cost": its cost in whole pounds,
# "needs": the one thing it needs}. The title line and any line
# without the two separator marks are not items and are skipped.
# Purpose: the notes are written for a person to read; this box
# turns them into the shape the planning boxes work with, so the
# learner's work starts at the planning, not at the parsing.
def parse_shop_notes(notes_text):
    items = []
    for line in notes_text.splitlines():
        if line.count("|") != 2:
            continue
        name_part, cost_part, needs_part = (part.strip() for part in line.split("|"))
        items.append({
            "item": name_part,
            "cost": int(cost_part.replace("cost", "").strip()),
            "needs": needs_part.replace("needs", "").strip(),
        })
    return items


# YOUR BOX 1: break the job into ordered steps. Take the list of
# items from parse_shop_notes and return the plan: a list of
# step dictionaries, one per item, in the notes' order, each in
# the shape {"step": its number, counting from 1, "item": the
# item name, "cost": the item's cost, "needs": the item's need,
# "done": False}. An empty item list returns an empty plan. It
# must never raise on items in this shape.
# Purpose: doing a job well starts with seeing the whole job.
# A written list of small steps, in order, each small enough to
# tick off, is what plan-then-act means in practice - the steps
# exist before any of them is done.
def build_plan(items):
    raise NotImplementedError("fill this box - see README step 5")


# YOUR BOX 2: check the whole plan BEFORE any action is taken.
# Walk the steps in order, adding each step's cost to a running
# total. A step is a problem when the thing it needs is not in
# AVAILABLE_RESOURCES, and a step is a problem when the running
# total first goes over WEEKLY_BUDGET at that step. Return
# {"ok": True, "problems": []} when there are no problems, and
# {"ok": False, "problems": a list of plain sentences, one per
# problem, each naming its step number and its item} when there
# are. It must never raise on a plan in this shape.
# Purpose: this check is the topic's heart. A step that cannot
# be done must surface here, on paper, while nothing has been
# bought, carried or promised yet - not halfway through the job,
# when the failure is expensive. Checking costs nothing; acting
# on an unchecked plan can cost the whole job.
def check_plan(plan):
    raise NotImplementedError("fill this box - see README step 6")


# YOUR BOX 3: tick one step off the checklist. Find the step
# with the given number, set its "done" value to True, and
# return {"ok": True}. When no step has that number, change
# nothing and return {"ok": False, "error": a plain sentence
# saying there is no step with that number}. It must never
# raise on a plan in this shape.
# Purpose: a checklist only helps if its ticks are true. One
# step, ticked when it is finished and not before, is how the
# household - and Penny - can see what is left at a glance.
def tick_off(plan, step_number):
    raise NotImplementedError("fill this box - see README step 7")


# YOUR BOX 4: re-plan when a step fails. Take the plan, the
# number of the step that cannot be done, and one replacement
# item in the parse_shop_notes shape - or None when there is no
# replacement. Return {"ok": True, "plan": a new plan} where the
# failed step is gone, the replacement (when given) is the last
# step, the steps are renumbered from 1 in their new order, and
# every step keeps the "done" value it already had (a new
# replacement starts not done). The plan you were given is not
# changed. When no step has the failed number, return
# {"ok": False, "error": a plain sentence saying so} and no new
# plan. It must never raise on a plan in this shape.
# Purpose: a failed step is information, not the end of the job.
# Re-planning on paper - swap the step, renumber, check again -
# is cheaper than improvising in the shop, and the new plan goes
# through the same check as the old one before anything is done.
def replan(plan, failed_step_number, replacement_item):
    raise NotImplementedError("fill this box - see README step 8")


# GIVEN AND FIXED - do not edit. Load the shop notes file beside
# this file and return its text.
# Purpose: the demonstration and a learner's own runs read the
# same notes the check reads, so everyone plans the same shop.
def load_shop_notes(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    # Load the weekly shop notes and read the items out of them.
    items = parse_shop_notes(load_shop_notes(HERE / NOTES_NAME))
    # Break the job into steps before anything is done.
    plan = build_plan(items)
    print("The plan:")
    for step in plan:
        print(f"  Step {step['step']}: buy {step['item']} "
              f"(cost {step['cost']}, needs {step['needs']})")
    # Check the whole plan first. The notes hold one step that
    # cannot be done, and it must surface here - before any
    # action is taken, while the plan is still only paper.
    checked = check_plan(plan)
    if not checked["ok"]:
        print("The plan has problems, so nothing is done yet:")
        for problem in checked["problems"]:
            print(" -", problem)
        # Re-plan on paper: drop the impossible step, put a
        # storable replacement in its place, and check again.
        fixed = replan(plan, 6, {"item": "tinned tomatoes", "cost": 2, "needs": "cupboard"})
        plan = fixed["plan"]
        print("The re-planned shop checks out:", check_plan(plan)["ok"])
    # Only a plan that checks out gets ticked off, step by step.
    for step in plan:
        tick_off(plan, step["step"])
    print("Steps ticked off:", sum(1 for step in plan if step["done"]), "of", len(plan))
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
