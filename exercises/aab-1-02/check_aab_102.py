#!/usr/bin/env python3
"""AAB 1.02 exercise check: eight everyday programs sorted into
chatbot, script, or agent, each defended in one line.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values -
# the check uses it to read sort.py's ANSWERS and REASONS boxes
# without running sort.py's printing doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; sort.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "sort.py"

# The answer key. The deciding facts: a chatbot only answers in words;
# a script follows the same fixed steps with no model deciding; an
# agent decides its next step, uses tools, and reads results.
KEY = {
    "1": "chatbot",
    "2": "script",
    "3": "agent",
    "4": "script",
    "5": "chatbot",
    "6": "agent",
    "7": "script",
    "8": "agent",
}

# The only labels the exercise accepts, spelled exactly as taught.
LABELS = ("chatbot", "script", "agent")


def main():
    # A missing file gets a plain message and exit code 1 (did not pass).
    if not TARGET.exists():
        print("FAIL: sort.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-02/.")
        return 1

    # Load sort.py as a module so its boxes can be read. If the file
    # itself has an error, Python's own report beats any guess this
    # check could make - so let a load error stop the check loudly.
    spec = importlib.util.spec_from_file_location("sort_answers", TARGET)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # A placeholder still present means the sorting step of the
    # README has not landed in the saved file yet.
    if any("REPLACE-WITH" in value for value in module.ANSWERS.values()):
        print("FAIL: a placeholder label is still in sort.py.")
        print("Fix: replace all eight REPLACE-WITH-LABEL lines with")
        print("chatbot, script, or agent, save, and run this check again.")
        return 1

    # The same placeholder test for the reasons box: a label with a
    # placeholder defence is a guess, and guesses do not pass here.
    if any("REPLACE-WITH" in value for value in module.REASONS.values()):
        print("FAIL: a placeholder reason is still in sort.py.")
        print("Fix: replace all eight REPLACE-WITH-REASON lines with")
        print("one line of your own words each, save, and check again.")
        return 1

    # Every label must be one of the three taught spellings; anything
    # else is most often a spelling slip, so name the entry plainly.
    for number, label in module.ANSWERS.items():
        if label not in LABELS:
            print("FAIL: program " + number + " has label '" + label + "'.")
            print("Fix: use exactly one of chatbot, script, or agent.")
            return 1

    # Every reason must carry real words - at least six of them - so
    # a one-word shrug cannot stand in for a defence.
    for number, reason in module.REASONS.items():
        if len(reason.split()) in (0, 1, 2, 3, 4, 5):
            print("FAIL: the reason for program " + number + " is too short.")
            print("Fix: defend the call in one full line of your own words,")
            print("naming the fact in the description that decided you.")
            return 1

    # The sorting itself: compare each label with the key, and collect
    # every miss, so one run of the check reports all of them at once.
    wrong = [n for n in KEY if module.ANSWERS.get(n) != KEY[n]]
    if wrong:
        print("FAIL: programs " + ", ".join(wrong) + " are sorted differently.")
        print("Fix: re-read each description and ask three questions - does")
        print("it only answer in words (chatbot), does it follow the same")
        print("fixed steps with no deciding (script), or does it decide")
        print("its next step and use tools (agent)? Then check again.")
        return 1

    # Every proof landed; state exactly what was proven.
    print("PASS: all eight programs are sorted - chatbots answer, scripts")
    print("follow orders, agents decide their next step - and every call")
    print("is defended in one line of your own words.")
    print("AAB 1.02 exercise complete: a model, instructions, tools, and a")
    print("loop - and the three-way sort that keeps them straight.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
