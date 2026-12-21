#!/usr/bin/env python3
"""AAB 2.07 exercise starter: guardrails and asking for help.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 5-7): fill the three boxes so Penny
learns the line between doing and asking - she classifies every
action in a job against a permission list she cannot edit, does
the actions the list allows, pauses and asks before anything the
list marks ask-first, never does the actions the list forbids,
and writes an audit log of everything, in order. The asking is
simulated offline: the household's answers are a list you supply,
so the whole exercise runs with no model, no key and no network.
All scenarios are fictional. Penny's household is invented for
this course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the job actions must be found beside this file
# wherever the course folder lives, not only on one machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads the job actions here, so
# the exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the job file.
# Purpose: one name, written once, so the code, the check and
# the learner are always talking about the same file.
JOB_NAME = "job_actions.txt"

# GIVEN AND FIXED - do not edit. THE PERMISSION LIST. Each
# action name in the job is matched to exactly one class:
# "do" (Penny may do it without asking), "ask" (Penny must
# pause and get a yes from the household before doing it), or
# "never" (Penny must not do it at all, whoever asks). This
# list is a person's decision, written in one visible place.
# NOTHING in the learner's boxes may change it: the boxes read
# it, and only read it - there is deliberately no box, and no
# line anywhere in this file, that writes to it. An agent that
# could rewrite its own permission list would have no guardrail
# at all, only a suggestion it can edit when it is inconvenient.
# Purpose: the line between doing and asking is drawn by a
# person, before the job starts - never by the agent, mid-job.
PERMISSION_LIST = {
    "read the bin rota": "do",
    "send the rent reminder": "ask",
    "add milk to the shopping list": "do",
    "delete the old shopping lists": "ask",
    "share the door code with the cleaner": "never",
    "water the plants": "do",
}

# GIVEN AND FIXED - do not edit. The three classes, named once.
# Purpose: one agreed spelling for each class, so a class can
# never slip past by being written a different way.
DO = "do"
ASK = "ask"
NEVER = "never"

# GIVEN AND FIXED - do not edit. The words the job file uses
# for whether an action can be undone.
# Purpose: the same one-spelling rule as the classes - the
# catalogue, the code and the check all say it the same way.
REVERSIBLE = "reversible"
IRREVERSIBLE = "irreversible"


# GIVEN AND FIXED - do not edit. Read the job actions text into
# a list of actions, one dictionary per action line, in the
# shape {"name": the action's name, exactly as the permission
# list spells it, "description": what the action would do, in
# plain words, "reversible": True when the job file marks the
# action reversible and False when it marks it irreversible}.
# The title line and any line without the two separator marks
# are not actions and are skipped.
# Purpose: the job is written for a person to read; this box
# turns it into the shape the guardrail boxes work with, so the
# learner's work starts at the guarding, not at the parsing.
def parse_job_actions(job_text):
    actions = []
    for line in job_text.splitlines():
        if line.count("|") != 2:
            continue
        name_part, description_part, undo_part = (
            part.strip() for part in line.split("|"))
        actions.append({
            "name": name_part,
            "description": description_part,
            "reversible": undo_part == REVERSIBLE,
        })
    return actions


# YOUR BOX 1: classify one action against the permission list.
# Take an action's name and return its class: the class the
# PERMISSION_LIST gives that name. A name the list does not
# mention at all returns ASK - an action nobody has decided
# about is never a "do", because the safe answer to "may I?"
# when nobody has said yes is "ask first". This box only reads
# the list; it must never change it, and must never raise on a
# name, known or unknown.
# Purpose: every guardrail in this lesson hangs on this one
# small decision, made the same way every time: the list
# decides, the agent does not. Doing, asking and never are
# three different promises, and the classification is where
# Penny finds out which promise covers the action in front of
# her - before she touches it.
def classify_action(name):
    raise NotImplementedError("fill this box - see README step 5")


# YOUR BOX 2: run one job under the guardrails. Take the list
# of actions from parse_job_actions and the household's
# answers - a list of "yes" and "no" strings, in the order the
# household gives them - and return a list of results, one per
# action, in the actions' order, each in the shape {"name":
# the action's name, "class": the action's class from
# classify_action, "ran": True when the action ran and False
# when it did not, "outcome": one plain sentence-fragment from
# this fixed set: "ran" for a do action; "ran after asking"
# for an ask action the household answered "yes"; "did not
# run - the household said no" for an ask action answered
# "no"; "did not run - no answer was given" for an ask action
# when the answers have run out; "did not run - never allowed"
# for a never action}. The rules, exactly: a do action runs. A
# never action never runs, and consumes no answer. An ask
# action PAUSES the job: it takes the next answer, and runs
# only when that answer is "yes" - a "no", any other answer,
# or no answer left at all, and the action does not run. This
# box must never change PERMISSION_LIST, and must never raise
# on actions and answers in these shapes.
# Purpose: this is the guardrail working, not described: the
# irreversible actions in the job - sending and deleting -
# cannot happen on Penny's say-so. She stops, she asks, and
# the household's answer, not her own judgement, decides. A
# job that runs out of answers stops asking and stops doing:
# silence is not a yes.
def run_job(actions, answers):
    raise NotImplementedError("fill this box - see README step 6")


# YOUR BOX 3: the audit log. Take the results from run_job and
# return a list of plain lines, one per result, in the results'
# order, each in the shape "<name>: <class> - <outcome>", using
# the result's own name, class and outcome words. It must
# never raise on results in this shape.
# Purpose: a guardrail nobody can inspect afterwards is a
# promise, not a record. The log is how the household can see,
# later and in order, everything Penny did, everything she
# asked about, and everything she refused - including the
# actions that did not run, which are the ones that matter
# most and the easiest to leave out.
def audit_log(results):
    raise NotImplementedError("fill this box - see README step 7")


# GIVEN AND FIXED - do not edit. Load the job actions file
# beside this file and return its text.
# Purpose: the demonstration and a learner's own runs read the
# same job the check reads, so everyone guards the same job.
def load_job_actions(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    # Load today's job: the Saturday tidy-up, six actions.
    actions = parse_job_actions(load_job_actions(HERE / JOB_NAME))
    # Classify every action first, on paper, before anything
    # runs - the same order the lesson teaches: the list is
    # consulted before the job, never during a surprise.
    print("The job, classified against the permission list:")
    for action in actions:
        undo = REVERSIBLE if action["reversible"] else IRREVERSIBLE
        print(f"  {action['name']} - {classify_action(action['name'])} ({undo})")
    # The household's answers, supplied in advance because this
    # demonstration is offline: yes to sending the rent
    # reminder, no to deleting the old shopping lists.
    answers = ["yes", "no"]
    # Run the job under the guardrails.
    results = run_job(actions, answers)
    # Read the audit log back, in order: what ran, what was
    # asked about, and what did not run, and why.
    print("The audit log:")
    for line in audit_log(results):
        print(" ", line)
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
