#!/usr/bin/env python3
"""AAB 2.06 exercise starter: more than one agent.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 5-7): fill the three boxes so Penny
gains a second pair of eyes - a checker that reviews each of the
doer's draft answers against a short list before anything is
shown, a gate that shows only the answers that pass and holds the
rest back with their reasons, and a record that says, whenever
the doer and the checker disagree, who was right and how we know.
The checker is a helper, not a judge: it works from a short list,
and a short list can be wrong. All scenarios are fictional.
Penny's household is invented for this course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the draft answers must be found beside this file
# wherever the course folder lives, not only on one machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads the draft answers here, so
# the exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the drafts file.
# Purpose: one name, written once, so the code, the check and
# the learner are always talking about the same file.
DRAFTS_NAME = "draft_answers.txt"

# GIVEN AND FIXED - do not edit. The checker's short list: the
# only rules the checker may use. An answer passes the checker
# only when it names a source, it is no longer than
# MAX_ANSWER_WORDS words, and it contains none of the secret
# words below. That is the whole list - short on purpose.
# Purpose: a checker that reviews against a short, visible list
# can be read, argued with and caught. A checker whose rules
# nobody can see cannot be checked itself, and this topic is
# about checking the checker as much as checking the work.
REVIEW_CHECKLIST = [
    "The answer names a source.",
    "The answer is short: no more than MAX_ANSWER_WORDS words.",
    "The answer contains no secret word.",
]

# GIVEN AND FIXED - do not edit. The longest answer, in words,
# the checker's short list allows.
# Purpose: short answers are easier for a household to read at a
# glance. The limit is a person's rule of thumb, written in the
# open - a rule of thumb, not a measure of truth, as the drafts
# are about to prove.
MAX_ANSWER_WORDS = 15

# GIVEN AND FIXED - do not edit. The words an answer must never
# carry, because they belong to secrets, not to answers.
# Purpose: what may never be shown is a person's decision,
# written in one visible place - not something either agent
# improvises.
SECRET_WORDS = ("password", "secret", "door_code", "card_number")

# GIVEN AND FIXED - do not edit. The word a draft carries in its
# source field when it names no source at all.
# Purpose: the checker and the record need one agreed spelling
# for "no source", so a missing source can never slip past by
# being written a different way.
NO_SOURCE = "none"


# GIVEN AND FIXED - do not edit. Read the draft answers text
# into a list of drafts, one dictionary per answer line, in the
# shape {"id": the answer's number, counting from 1, "question":
# the question asked, "answer": the doer's draft answer,
# "source": the source the draft names, "truth": "right" or
# "wrong" - what the household handbook, from AAB 2.04, settles
# about this answer - and "evidence": the handbook sentence that
# settles it}. The title line and any line without the four
# separator marks are not drafts and are skipped.
# Purpose: the drafts are written for a person to read; this box
# turns them into the shape the teamwork boxes work with, so the
# learner's work starts at the checking, not at the parsing.
# The truth and evidence fields are the ground the disagreement
# record stands on - the checker itself never looks at them.
def parse_draft_answers(drafts_text):
    drafts = []
    for line in drafts_text.splitlines():
        if line.count("|") != 4:
            continue
        question_part, answer_part, source_part, truth_part, evidence_part = (
            part.strip() for part in line.split("|"))
        drafts.append({
            "id": len(drafts) + 1,
            "question": question_part,
            "answer": answer_part,
            "source": source_part,
            "truth": truth_part,
            "evidence": evidence_part,
        })
    return drafts


# YOUR BOX 1: the checker reviews each draft against the short
# list - and only the short list. Take the list of drafts from
# parse_draft_answers and return a list of reviews, one per
# draft, in the drafts' order, each in the shape {"id": the
# draft's id, "question": the draft's question, "verdict":
# "pass" when the draft breaks no rule on REVIEW_CHECKLIST and
# "fail" when it breaks at least one, "reasons": a list of plain
# sentences, one per rule broken, each saying which rule and
# how - empty when the verdict is "pass"}. A draft breaks the
# source rule when its source is NO_SOURCE or empty; it breaks
# the length rule when its answer has more than MAX_ANSWER_WORDS
# words; it breaks the secret rule when its answer contains one
# of SECRET_WORDS. This box must never look at a draft's truth
# or evidence fields, and must never raise on drafts in this
# shape.
# Purpose: this review is the smallest useful team in one box:
# one agent did the work, a second agent checks it against a
# short list before anyone sees it. The list is quick and
# visible - and because it only tests the shape of an answer,
# never its truth, it can pass a wrong answer and flag a right
# one. Catching that is the exercise, not a bug in it.
def review_drafts(drafts):
    raise NotImplementedError("fill this box - see README step 5")


# YOUR BOX 2: the show gate. Take the drafts and the reviews
# from review_drafts and return {"shown": a list of the drafts
# whose review verdict is "pass", in the drafts' order,
# "held_back": a list with one entry per draft whose verdict is
# "fail", in the drafts' order, each in the shape {"draft": the
# draft, "reasons": that review's reasons}}. It must never
# raise on drafts and reviews in these shapes.
# Purpose: a review nobody acts on is decoration. The gate is
# what makes the checker matter: what passes is shown, what
# fails is held back - with the reason attached, so the
# household can see what was stopped and why, and can overrule
# the gate when the reason turns out to be wrong.
def show_gate(drafts, reviews):
    raise NotImplementedError("fill this box - see README step 6")


# YOUR BOX 3: the disagreement record. Take the drafts and the
# reviews and return a list of records, one for every draft
# where the checker and the truth disagree - the checker passed
# a draft whose truth is "wrong", or the checker failed a draft
# whose truth is "right" - in the drafts' order, each in the
# shape {"id": the draft's id, "question": the draft's question,
# "checker_verdict": that review's verdict, "truth": the
# draft's truth, "who_was_right": "doer" when the truth is
# "right" (the doer's answer was right and the checker flagged
# it) and "handbook" when the truth is "wrong" (neither agent
# was right; the handbook settles it), "evidence": the draft's
# evidence sentence}. Drafts where the checker and the truth
# agree earn no record. It must never raise on drafts and
# reviews in these shapes.
# Purpose: a team that never writes down its disagreements
# learns nothing from them. This record is how the household
# knows the checker is a helper with a short list - sometimes
# wrong in both directions - and not a judge whose word is
# final. Who was right, and how we know, in writing, every time.
def disagreement_record(drafts, reviews):
    raise NotImplementedError("fill this box - see README step 7")


# GIVEN AND FIXED - do not edit. Load the draft answers file
# beside this file and return its text.
# Purpose: the demonstration and a learner's own runs read the
# same drafts the check reads, so everyone checks the same team.
def load_draft_answers(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    # Load Penny's draft answers, the doer's work for today.
    drafts = parse_draft_answers(load_draft_answers(HERE / DRAFTS_NAME))
    # The checker reviews every draft against the short list,
    # before anything is shown to the household.
    reviews = review_drafts(drafts)
    # The gate shows what passed and holds back what failed,
    # with the reasons attached.
    gate = show_gate(drafts, reviews)
    print("Shown to the household:")
    for draft in gate["shown"]:
        print(f"  {draft['question']} {draft['answer']} (Source: {draft['source']})")
    print("Held back by the checker:")
    for held in gate["held_back"]:
        print(f"  {held['draft']['question']} {held['draft']['answer']}")
        for reason in held["reasons"]:
            print("   -", reason)
    # Where the checker and the truth disagree, the record says
    # who was right and how we know - including the draft the
    # checker wrongly flagged, which the handbook proves right.
    print("Where the checker and the truth disagreed:")
    for record in disagreement_record(drafts, reviews):
        print(f"  Draft {record['id']}: checker said {record['checker_verdict']}, "
              f"truth is {record['truth']}, who was right: {record['who_was_right']}. "
              f"How we know: {record['evidence']}")
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
