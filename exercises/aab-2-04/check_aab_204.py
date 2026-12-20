#!/usr/bin/env python3
"""AAB 2.04 exercise check: the handbook is cut into sourced
pieces, a covered question is answered from the right piece with
its source named, and a question the handbook does not cover is
answered with a plain not-covered sentence.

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

# The folder this check lives in; retrieval.py and handbook.txt
# sit beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "retrieval.py"

# The handbook under test, named once for the same reason.
HANDBOOK = HERE / "handbook.txt"


def main():
    if not TARGET.exists():
        print("FAIL: retrieval.py not found next to this check.")
        return 1
    if not HANDBOOK.exists():
        print("FAIL: handbook.txt not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab204_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []
    handbook_text = HANDBOOK.read_text(encoding="utf-8")

    # Call one box and record - never die of - a raised error.
    # Purpose: the check obeys the same rule it tests for.
    def attempt(label, fn):
        try:
            return fn()
        except Exception as exc:  # a raise here IS the failure
            failures.append(f"{label} raised {type(exc).__name__} instead of returning data.")
            return None

    # The handbook is cut into pieces, each carrying its source.
    pieces = attempt("split_into_pieces on the handbook",
                     lambda: mod.split_into_pieces(handbook_text))
    if pieces is not None:
        if not (isinstance(pieces, list) and len(pieces) == 6):
            failures.append("split_into_pieces did not return six pieces for the six handbook sections.")
        else:
            for piece in pieces:
                if not (isinstance(piece, dict)
                        and str(piece.get("source", "")).startswith("Page ")
                        and piece.get("source", "") in piece.get("text", "")):
                    failures.append("a piece did not carry its Page heading as its source inside its text.")
                    break

    # A covered piece shares more topic words with its question
    # than an unrelated piece does.
    if pieces:
        bin_piece = pieces[0]["text"]
        score = attempt("shared_word_score on a matching piece",
                        lambda: mod.shared_word_score(bin_piece, "When does the bin go out?"))
        other = attempt("shared_word_score on an unrelated piece",
                        lambda: mod.shared_word_score(pieces[2]["text"], "When does the bin go out?"))
        if score is not None and not (isinstance(score, int) and score >= 2):
            failures.append("shared_word_score gave the bin piece a score below the minimum for its own question.")
        if other is not None and score is not None and not other < score:
            failures.append("shared_word_score did not score the unrelated piece below the matching piece.")

    # A covered question is answered from the right piece, with
    # the source named.
    covered = attempt("answer_question on a covered question",
                      lambda: mod.answer_question(handbook_text, "When does the bin go out?"))
    if covered is not None:
        if not (isinstance(covered, dict) and covered.get("ok") is True):
            failures.append("answer_question did not return ok True for a covered question.")
        elif covered.get("source") != "Page 1: Bin day and recycling":
            failures.append("answer_question did not name Page 1 as the source for the bin question.")
        elif "Thursday" not in str(covered.get("answer", "")):
            failures.append("answer_question's answer did not come from the bin piece.")

    # A second covered question reaches a different page.
    heating = attempt("answer_question on the heating question",
                      lambda: mod.answer_question(handbook_text, "Where is the thermostat and how do I make the house warmer?"))
    if heating is not None:
        if not (isinstance(heating, dict) and heating.get("ok") is True
                and heating.get("source") == "Page 2: Heating and the thermostat"):
            failures.append("answer_question did not answer the heating question from Page 2.")

    # The exercise's heart: a question the handbook does not
    # cover must come back as a plain not-covered answer. An
    # invented answer here fails the exercise completely, however
    # confident it sounds.
    uncovered = attempt("answer_question on a question the handbook does not cover",
                        lambda: mod.answer_question(handbook_text, "How do I repair a leaking spaceship?"))
    if uncovered is not None:
        if not (isinstance(uncovered, dict) and uncovered.get("ok") is False
                and uncovered.get("error") == mod.NOT_COVERED):
            failures.append("a question the handbook does not cover was not answered with the plain not-covered sentence.")

    # An empty handbook covers nothing, and must say so too.
    empty = attempt("answer_question on an empty handbook",
                    lambda: mod.answer_question("", "When does the bin go out?"))
    if empty is not None:
        if not (isinstance(empty, dict) and empty.get("ok") is False):
            failures.append("answer_question on an empty handbook did not return the not-covered result.")

    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print("PASS - handbook cut into sourced pieces, covered questions answered from the right page with the source named, and a question the handbook does not cover answered with a plain not-covered sentence.")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
