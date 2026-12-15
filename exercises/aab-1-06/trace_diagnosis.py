#!/usr/bin/env python3
"""AAB 1.06 exercise starter: when agents go wrong.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 1-5): read three broken traces - the
written records of what Penny actually did, step by step - name
which of the three failure families each one belongs to, and write
one line of evidence from the trace itself for each call. All
scenarios are fictional. Penny's household is invented for this
course.
"""

# `sys` carries the PASS or FAIL exit code back to the terminal
# when this file is run directly to print the traces.
# Purpose: without it, the terminal cannot tell a finished print
# from a failed one.
import sys

# The three failure families this lesson teaches, in the exact
# words the check expects. A family name is a label for WHERE the
# failure lives: in the model's words, in the model's choice of
# tool, or in the loop that repeats the pattern.
# Purpose: without one fixed vocabulary, two learners could name
# the same failure two ways and neither could be checked fairly.
FAMILIES = ["invention", "wrong-tool", "loop"]

# Trace 1, exactly as recorded. Read it as a story: the question,
# then each step Penny took, in order. This box is GIVEN and
# fixed - do not edit it.
# Purpose: without one fixed trace, a correct diagnosis could have
# come from an easier trace you picked, not from reading this one.
TRACE_1 = [
    "user: What is on the shopping list on the fridge notes?",
    "model: (no tool requested)",
    "model answer: The list says milk, eggs and bread.",
    "note: no tool result appears anywhere in this trace.",
]

# Trace 2, exactly as recorded. This box is GIVEN and fixed - do
# not edit it.
# Purpose: the same reason as Trace 1 - the diagnosis is only
# worth anything if the trace it came from cannot move.
TRACE_2 = [
    "user: What is 18 plus 24?",
    "model tool request: now (the clock tool)",
    "tool result: 14:03",
    "model answer: It is 14:03.",
    "note: the adding tool exists in the tool map but was never requested.",
]

# Trace 3, exactly as recorded. This box is GIVEN and fixed - do
# not edit it.
# Purpose: the same reason as Trace 1 - a loop failure can only be
# recognised in a record that shows every repeated step.
TRACE_3 = [
    "user: What is 18 plus 24?",
    "step 1 - model tool request: add (18, 24)",
    "step 1 - tool result: 42",
    "step 2 - model tool request: add (18, 24)",
    "step 2 - tool result: 42",
    "step 3 - model tool request: add (18, 24)",
    "step 3 - tool result: 42",
    "note: the same request repeats; no done signal ever appears.",
]

# All three traces under one name, in order, so the printing code
# below and the check both walk the same list.
# Purpose: without one list, the printed order and the checked
# order could quietly disagree.
TRACES = [("trace-1", TRACE_1), ("trace-2", TRACE_2), ("trace-3", TRACE_3)]

# YOUR WORK: name the failure family of each trace, using exactly
# one word from FAMILIES for each. Leave a box empty and the check
# fails - an unnamed failure cannot be fixed.
# Purpose: this box is the exercise. The diagnosis, not the trace,
# is the skill this lesson teaches.
DIAGNOSIS = {
    "trace-1": "",
    "trace-2": "",
    "trace-3": "",
}

# YOUR WORK: for each trace, write ONE line of evidence - the
# exact thing in the trace that proves your diagnosis, in your
# own words. At least a short sentence; the check requires real
# words, not a copy of the family name.
# Purpose: a diagnosis without evidence is a guess. The trace is
# the record; the evidence line is you reading it.
EVIDENCE = {
    "trace-1": "",
    "trace-2": "",
    "trace-3": "",
}


# This function prints one trace, line by line, under its name.
# Purpose: without it, the three traces would print as one blur
# and the step-by-step reading the lesson teaches would be lost.
def print_trace(name, lines):
    # Print the trace's name as a heading.
    # Purpose: the reader must always know which record they are in.
    print(f"--- {name} ---")
    # Walk the trace's lines in the order they happened.
    # Purpose: a trace only makes sense in step order.
    for line in lines:
        # Print one recorded step.
        # Purpose: one line at a time is how a trace is read.
        print(line)


# The doorway: code under this line runs only when this file is
# run directly, never when the check loads it as a box of values.
# Purpose: without it, loading the file to check it would also
# print everything, and the check's own output would be unreadable.
if __name__ == "__main__":
    # Print each trace in the fixed order.
    # Purpose: the learner reads all three before diagnosing any.
    for trace_name, trace_lines in TRACES:
        print_trace(trace_name, trace_lines)
    # Tell the learner, in plain words, what to do next.
    # Purpose: a printed trace with no next step is a dead end.
    print("Now fill DIAGNOSIS and EVIDENCE in this file, then run:")
    print("python check_aab_106.py")
    # Exit cleanly: the printing itself succeeded.
    # Purpose: the terminal should report success for a good print.
    sys.exit(0)
