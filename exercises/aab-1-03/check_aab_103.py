#!/usr/bin/env python3
"""AAB 1.03 exercise check: Penny's answers changed by changing
nothing but her instructions - two instruction sets, one fixed
question, and proof that only the instructions moved.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values -
# the check uses it to read talk.py's boxes and its build_messages
# builder without running talk.py's doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; talk.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "talk.py"

# Penny v0's original instructions, word for word. Version A in
# talk.py must still match this exactly; if A moved, the experiment
# no longer starts from Penny v0 and its result proves nothing.
ORIGINAL_A = (
    "You are Penny, a friendly household helper. "
    "Answer questions about the house briefly and in plain words."
)

# The one fixed question, word for word from Penny v0. If the
# question moved, a different answer could have come from the new
# question instead of from the rewritten instructions.
ORIGINAL_QUESTION = "Where do we keep the spare house key?"

# The fixed temperature from Penny v0. If it moved, livelier or
# steadier wording could be mistaken for an instructions effect.
ORIGINAL_TEMPERATURE = 0.2


def main():
    # A missing file gets a plain message and exit code 1 (did not pass).
    if not TARGET.exists():
        print("FAIL: talk.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-03/.")
        return 1

    # Load talk.py as a module so its boxes can be read. If the file
    # itself has an error, Python's own report beats any guess this
    # check could make - so let a load error stop the check loudly.
    spec = importlib.util.spec_from_file_location("talk_answers", TARGET)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # A placeholder still present in INSTRUCTIONS_B means the writing
    # step of the README has not landed in the saved file yet.
    if "REPLACE-WITH" in module.INSTRUCTIONS_B:
        print("FAIL: the placeholder is still in INSTRUCTIONS_B in talk.py.")
        print("Fix: replace REPLACE-WITH-YOUR-INSTRUCTIONS with your own")
        print("rewritten instructions for Penny, save, and check again.")
        return 1

    # Version A must still be Penny v0's original, word for word.
    # A tampered starting point breaks the whole comparison, so this
    # is checked before anything about version B is judged.
    if module.INSTRUCTIONS_A != ORIGINAL_A:
        print("FAIL: INSTRUCTIONS_A no longer matches Penny v0's original.")
        print("Fix: restore INSTRUCTIONS_A word for word from Penny v0 -")
        print("version A is given and fixed; only version B is yours.")
        return 1

    # Version B must actually differ from version A; identical
    # instructions would send identical system messages, and no
    # answer could move for the reason this exercise teaches.
    if module.INSTRUCTIONS_B == module.INSTRUCTIONS_A:
        print("FAIL: INSTRUCTIONS_B is the same as INSTRUCTIONS_A.")
        print("Fix: rewrite the instructions in your own way - a new")
        print("character, a new rule, or a new shape for the answer.")
        return 1

    # Version B must carry real words - at least six of them - so a
    # one-word shrug cannot stand in for a set of instructions.
    if len(module.INSTRUCTIONS_B.split()) in (0, 1, 2, 3, 4, 5):
        print("FAIL: INSTRUCTIONS_B is too short.")
        print("Fix: write a full set of instructions, at least six words,")
        print("saying who Penny is and how she should answer.")
        return 1

    # The question must still be the fixed question, word for word.
    # A moved question is a second change, and this experiment allows
    # exactly one change at a time.
    if module.QUESTION != ORIGINAL_QUESTION:
        print("FAIL: QUESTION no longer matches the fixed question.")
        print("Fix: restore QUESTION word for word - the question is")
        print("given and fixed; only the instructions are yours to move.")
        return 1

    # The temperature must still be the fixed value from Penny v0.
    # A moved temperature is another second change hiding in the run.
    if module.TEMPERATURE != ORIGINAL_TEMPERATURE:
        print("FAIL: TEMPERATURE is no longer 0.2.")
        print("Fix: restore TEMPERATURE to 0.2 - it is given and fixed")
        print("for this exercise, so wording steadiness cannot move.")
        return 1

    # Build both message lists with talk.py's own builder, the same
    # builder the live run uses, so the check judges the real thing.
    messages_a = module.build_messages(module.INSTRUCTIONS_A)
    messages_b = module.build_messages(module.INSTRUCTIONS_B)

    # Both lists must have the same length; a longer or shorter list
    # would be a structural change, not an instructions change.
    if len(messages_a) != len(messages_b):
        print("FAIL: the two message lists have different lengths.")
        print("Fix: build_messages must return two messages for every")
        print("set of instructions - a system message, then the question.")
        return 1

    # The roles must be system then user, in that order, in both
    # lists; any other shape is not the shape Penny v0 taught.
    for label, messages in (("A", messages_a), ("B", messages_b)):
        roles = [message["role"] for message in messages]
        if roles != ["system", "user"]:
            print("FAIL: message list " + label + " has roles " + str(roles) + ".")
            print("Fix: build_messages must return the system message")
            print("first and the user message second, in that order.")
            return 1

    # The user content must be identical in both lists - the same
    # fixed question, word for word, in each.
    if messages_a[1]["content"] != messages_b[1]["content"]:
        print("FAIL: the user message differs between the two lists.")
        print("Fix: both lists must carry the same fixed QUESTION as")
        print("the user message; only the system content may differ.")
        return 1

    # The system content must be the only difference, and it must be
    # a real difference: A carries INSTRUCTIONS_A, B carries
    # INSTRUCTIONS_B, and those two are already proven different.
    if messages_a[0]["content"] != module.INSTRUCTIONS_A:
        print("FAIL: list A's system message is not INSTRUCTIONS_A.")
        print("Fix: build_messages must place the instructions it is")
        print("given into the system message, unchanged.")
        return 1
    if messages_b[0]["content"] != module.INSTRUCTIONS_B:
        print("FAIL: list B's system message is not INSTRUCTIONS_B.")
        print("Fix: build_messages must place the instructions it is")
        print("given into the system message, unchanged.")
        return 1
    if messages_a[0]["content"] == messages_b[0]["content"]:
        print("FAIL: the two system messages are the same.")
        print("Fix: the system messages must differ - that difference")
        print("is the one change this whole exercise is built on.")
        return 1

    # Every proof landed; state exactly what was proven.
    print("PASS: only the instructions moved - INSTRUCTIONS_A is Penny")
    print("v0's original word for word, the question and temperature are")
    print("still fixed, and the two message lists differ only in the")
    print("system message content.")
    print("AAB 1.03 exercise complete: one change at a time, everything")
    print("else held fixed, so any difference in the answers came from")
    print("the instructions alone.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
