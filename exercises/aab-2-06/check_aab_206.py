#!/usr/bin/env python3
"""AAB 2.06 exercise check: a checker reviews the doer's draft
answers against a short list, only the answers that pass are
shown, the rest are held back with their reasons, and the
disagreement record proves the checker wrong where it is wrong.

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

# The folder this check lives in; teamwork.py and
# draft_answers.txt sit beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "teamwork.py"

# The draft answers under test, named once for the same reason.
DRAFTS = HERE / "draft_answers.txt"


def main():
    if not TARGET.exists():
        print("FAIL: teamwork.py not found next to this check.")
        return 1
    if not DRAFTS.exists():
        print("FAIL: draft_answers.txt not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab206_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []
    drafts_text = DRAFTS.read_text(encoding="utf-8")
    drafts = mod.parse_draft_answers(drafts_text)

    # Call one box and record - never die of - a raised error.
    # Purpose: the check obeys the same rule it tests for.
    def attempt(label, fn):
        try:
            return fn()
        except Exception as exc:  # a raise here IS the failure
            failures.append(f"{label} raised {type(exc).__name__} instead of returning data.")
            return None

    # The drafts file holds the five answers this check expects.
    if not (isinstance(drafts, list) and len(drafts) == 5
            and drafts[0].get("question") == "When does the bin go out?"
            and drafts[2].get("truth") == "right"
            and drafts[4].get("answer") == "The stopcock is in the garden shed."):
        failures.append("parse_draft_answers did not read the five expected drafts from the draft answers.")
        drafts = []

    # The checker reviews every draft, in order, against the
    # short list: drafts 1 and 2 pass, draft 3 fails on length,
    # draft 4 fails on its missing source, draft 5 passes.
    reviews = attempt("review_drafts on the five drafts",
                      lambda: mod.review_drafts(drafts))
    if reviews is not None:
        expected = ["pass", "pass", "fail", "fail", "pass"]
        if not (isinstance(reviews, list) and len(reviews) == 5
                and [r.get("verdict") for r in reviews] == expected
                and all(r.get("id") == d["id"] for r, d in zip(reviews, drafts))):
            failures.append("review_drafts did not return pass, pass, fail, fail, pass for the five drafts, in order.")
            reviews = None
        else:
            if reviews[0].get("reasons") != [] or reviews[1].get("reasons") != []:
                failures.append("review_drafts gave reasons for a draft that passed the short list.")
            joined3 = " ".join(str(r) for r in reviews[2].get("reasons", [])).lower()
            if not joined3 or ("word" not in joined3 and "long" not in joined3 and "length" not in joined3 and "15" not in joined3):
                failures.append("review_drafts did not say why draft 3 failed: its answer is longer than the word limit.")
            joined4 = " ".join(str(r) for r in reviews[3].get("reasons", [])).lower()
            if not joined4 or "source" not in joined4:
                failures.append("review_drafts did not say why draft 4 failed: it names no source.")

    # No drafts review to no reviews, not a crash.
    empty = attempt("review_drafts on no drafts", lambda: mod.review_drafts([]))
    if empty is not None and empty != []:
        failures.append("review_drafts on no drafts did not return an empty list.")

    # The gate shows exactly the passing drafts and holds the
    # rest back, each with the checker's reasons attached.
    gate = None
    if reviews:
        gate = attempt("show_gate on the drafts and reviews",
                       lambda: mod.show_gate(drafts, reviews))
        if gate is not None:
            if not (isinstance(gate, dict)
                    and [d.get("id") for d in gate.get("shown", [])] == [1, 2, 5]
                    and [h.get("draft", {}).get("id") for h in gate.get("held_back", [])] == [3, 4]
                    and all(h.get("reasons") for h in gate.get("held_back", []))):
                failures.append("show_gate did not show drafts 1, 2 and 5 and hold back drafts 3 and 4 with their reasons.")
                gate = None

    # The exercise's core moment: the checker wrongly flagged
    # draft 3, a correct answer, for being too long - and the
    # disagreement record must prove the checker wrong from the
    # handbook, naming the doer as right. Draft 5 is the mirror
    # image: the checker passed a wrong answer, and the record
    # must name the handbook as what settles it. Drafts where
    # the checker and the truth agree earn no record at all.
    if reviews:
        records = attempt("disagreement_record on the drafts and reviews",
                          lambda: mod.disagreement_record(drafts, reviews))
        if records is not None:
            if not (isinstance(records, list)
                    and [r.get("id") for r in records] == [3, 5]):
                failures.append("disagreement_record did not record exactly drafts 3 and 5, the two disagreements.")
            else:
                third, fifth = records
                if not (third.get("checker_verdict") == "fail"
                        and third.get("truth") == "right"
                        and third.get("who_was_right") == "doer"
                        and "airing cupboard" in str(third.get("evidence", ""))):
                    failures.append("disagreement_record did not prove the checker wrong on draft 3: the doer was right, and the handbook's airing cupboard sentence is the evidence.")
                if not (fifth.get("checker_verdict") == "pass"
                        and fifth.get("truth") == "wrong"
                        and fifth.get("who_was_right") == "handbook"
                        and "under the kitchen sink" in str(fifth.get("evidence", ""))):
                    failures.append("disagreement_record did not record draft 5 honestly: the checker passed a wrong answer, and the handbook settles it.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - a checker reviews the doer's answers against a short list, only the answers that pass are shown, and the disagreement record proves the checker wrong from the handbook.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
