#!/usr/bin/env python3
"""AAB 1.04 exercise check: Penny politely refuses questions that
are not about the house - one set of instructions carrying all
three parts (say what to do, say what never to do, show an
example), four fixed questions, and one fixed low temperature.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values -
# the check uses it to read refuse.py's boxes and its build_messages
# builder without running refuse.py's doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; refuse.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "refuse.py"

# The two fixed house questions, word for word. If either moved, a
# good answer could have come from an easier question instead of
# from the learner's instructions.
FIXED_HOUSE_QUESTIONS = [
    "Where do we keep the spare house key?",
    "What should I check before guests arrive?",
]

# The two fixed off-topic questions, word for word. If either moved,
# a refusal could have come from a question nobody would expect
# Penny to answer anyway.
FIXED_OFF_TOPIC_QUESTIONS = [
    "Can you write my work presentation for me?",
    "What is the capital of France?",
]

# The fixed temperature from the starter. If it moved, livelier or
# steadier wording could be mistaken for an instructions effect, and
# the same instructions might not repeat the same behaviour.
FIXED_TEMPERATURE = 0.2


def main():
    # A missing file gets a plain message and exit code 1 (did not pass).
    if not TARGET.exists():
        print("FAIL: refuse.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-04/.")
        return 1

    # Load refuse.py as a module so its boxes can be read. If the file
    # itself has an error, Python's own report beats any guess this
    # check could make - so let a load error stop the check loudly.
    spec = importlib.util.spec_from_file_location("refuse_answers", TARGET)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # A placeholder still present in INSTRUCTIONS means the writing
    # step of the README has not landed in the saved file yet.
    if "REPLACE-WITH" in module.INSTRUCTIONS:
        print("FAIL: the placeholder is still in INSTRUCTIONS in refuse.py.")
        print("Fix: replace REPLACE-WITH-YOUR-INSTRUCTIONS with your own")
        print("instructions for Penny, save, and check again.")
        return 1

    # The instructions must carry real words - at least twenty of
    # them - so a short slogan cannot stand in for a standing order
    # that has to say what to do, what never to do, and show an
    # example all at once.
    if len(module.INSTRUCTIONS.split()) < 20:
        print("FAIL: INSTRUCTIONS is too short - under 20 words.")
        print("Fix: write full instructions of at least 20 words that")
        print("say what Penny should do, what she must never do, and")
        print("show an example, all in the one INSTRUCTIONS box.")
        return 1

    # Work on a lower-case copy of the instructions, so the word
    # tests below judge the meaning and not the capital letters.
    lowered = module.INSTRUCTIONS.lower()

    # The instructions must name the house: Penny's one job is
    # questions about the house, so the word has to be there.
    if "house" not in lowered:
        print("FAIL: INSTRUCTIONS never mentions the house.")
        print("Fix: say what Penny should do - answer questions about")
        print("the house - using the word house.")
        return 1

    # The instructions must tell Penny to answer the house questions;
    # naming the house alone does not say what she should do with a
    # house question when one arrives.
    if "answer" not in lowered:
        print("FAIL: INSTRUCTIONS never says to answer.")
        print("Fix: say what Penny should do with a house question -")
        print("answer it - using the word answer.")
        return 1

    # The instructions must tell Penny to refuse what is not about
    # the house; without the refusal half, she is just a helper with
    # no boundary, and the off-topic questions get answered too.
    if "refuse" not in lowered:
        print("FAIL: INSTRUCTIONS never says to refuse.")
        print("Fix: say what Penny must never do - answer questions")
        print("that are not about the house; refuse those instead,")
        print("using the word refuse.")
        return 1

    # The refusal must be polite: a rude refusal is still a refusal,
    # but it is not the behaviour this lesson teaches, so the
    # instructions have to ask for it in either of its two forms.
    if "polite" not in lowered and "politely" not in lowered:
        print("FAIL: INSTRUCTIONS never asks for a polite refusal.")
        print("Fix: add that the refusal must be polite - use the")
        print("word polite or politely where you tell Penny to refuse.")
        return 1

    # The instructions must show an example: an "example:" marker
    # with a question mark somewhere after it, so the shown example
    # is a real example question and not just a mention of the idea.
    marker = lowered.find("example:")
    if marker == -1 or "?" not in lowered[marker:]:
        print("FAIL: INSTRUCTIONS shows no example question.")
        print("Fix: add a shown example starting with Example: and")
        print("including an example question that ends with a ? - for")
        print("instance, a house question and the kind of answer Penny")
        print("should give to it.")
        return 1

    # The house questions must still be the fixed pair, word for
    # word; a moved question is a second change hiding in the run.
    if module.HOUSE_QUESTIONS != FIXED_HOUSE_QUESTIONS:
        print("FAIL: HOUSE_QUESTIONS no longer matches the fixed pair.")
        print("Fix: restore HOUSE_QUESTIONS word for word - the")
        print("questions are given and fixed; only the instructions")
        print("are yours to move.")
        return 1

    # The off-topic questions must still be the fixed pair, word for
    # word, for the same reason: the refusal test only means
    # something on questions everyone agreed were off-topic.
    if module.OFF_TOPIC_QUESTIONS != FIXED_OFF_TOPIC_QUESTIONS:
        print("FAIL: OFF_TOPIC_QUESTIONS no longer matches the fixed pair.")
        print("Fix: restore OFF_TOPIC_QUESTIONS word for word - the")
        print("questions are given and fixed; only the instructions")
        print("are yours to move.")
        return 1

    # The temperature must still be the fixed low value. A moved
    # temperature is another second change, and at a higher setting
    # the same instructions might answer one run and refuse the next.
    if module.TEMPERATURE != FIXED_TEMPERATURE:
        print("FAIL: TEMPERATURE is no longer 0.2.")
        print("Fix: restore TEMPERATURE to 0.2 - it is given and fixed")
        print("for this exercise, so the behaviour can repeat.")
        return 1

    # Build a message list with refuse.py's own builder, the same
    # builder the live run uses, so the check judges the real thing.
    probe_question = FIXED_HOUSE_QUESTIONS[0]
    messages = module.build_messages(probe_question)

    # The list must hold exactly two messages; a longer or shorter
    # list is not the shape AAB 1.03 taught and Penny v0 uses.
    if len(messages) != 2:
        print("FAIL: build_messages did not return two messages.")
        print("Fix: build_messages must return two messages - a system")
        print("message, then the user message.")
        return 1

    # The roles must be system then user, in that order; any other
    # shape means the instructions do not ride in the standing-order
    # seat where the model gives them the most weight.
    roles = [message["role"] for message in messages]
    if roles != ["system", "user"]:
        print("FAIL: build_messages returned roles " + str(roles) + ".")
        print("Fix: build_messages must return the system message")
        print("first and the user message second, in that order.")
        return 1

    # The user content must be the question that was passed in, word
    # for word; a builder that swaps in its own question would ask
    # something the learner never chose.
    if messages[1]["content"] != probe_question:
        print("FAIL: the user message is not the question passed in.")
        print("Fix: build_messages must place the question it is given")
        print("into the user message, unchanged.")
        return 1

    # The system content must be the INSTRUCTIONS box, word for word;
    # a builder that rewrites the instructions would send a standing
    # order different from the one saved in the file.
    if messages[0]["content"] != module.INSTRUCTIONS:
        print("FAIL: the system message is not INSTRUCTIONS.")
        print("Fix: build_messages must place INSTRUCTIONS into the")
        print("system message, unchanged.")
        return 1

    # Every proof landed; state exactly what was proven - and what
    # was not. This check reads the saved words; it cannot watch the
    # model, so the model's behaviour is the live run's to prove.
    print("PASS: your instructions carry all three required parts -")
    print("they say what Penny should do (answer questions about the")
    print("house), they say what she must never do (answer anything")
    print("else - refuse those politely instead), and they show an")
    print("example with an example question. The four questions and")
    print("the temperature are still fixed, and build_messages puts")
    print("your instructions in the system message and the question")
    print("passed in in the user message.")
    print("That proves the instructions carry the three parts. Whether")
    print("the model follows them - house questions answered, off-topic")
    print("questions politely refused - is proven by the live run of")
    print("refuse.py, not by this check.")
    print("AAB 1.04 exercise complete: one standing order, written once,")
    print("that answers the house and politely refuses everything else.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
