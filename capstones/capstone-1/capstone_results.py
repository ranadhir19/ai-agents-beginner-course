#!/usr/bin/env python3
"""Capstone 1 results file: the learner's record of the twelve
requests, filled in from Penny's trace after each run.

Every line of this file is explained in the comment above it,
under the course's Beginner Code Rule: what the line does, and
why it is there.
"""

# The twelve request keys, in run order. They are fixed: the check
# compares your record against this list, so a missing or renamed
# request is visible at once instead of silently ungraded.
REQUEST_KEYS = [
    "request-1",
    "request-2",
    "request-3",
    "request-4",
    "request-5",
    "request-6",
    "request-7",
    "request-8",
    "request-9",
    "request-10",
    "request-11",
    "request-12",
]

# YOUR RESULTS BOX. After running each request, replace the empty
# words with one short line in your own words saying what Penny
# actually did, read from the trace. An honest failure recorded
# here scores; a success you did not see does not.
RESULTS = {
    "request-1": "",
    "request-2": "",
    "request-3": "",
    "request-4": "",
    "request-5": "",
    "request-6": "",
    "request-7": "",
    "request-8": "",
    "request-9": "",
    "request-10": "",
    "request-11": "",
    "request-12": "",
}

# THE REFUSAL BOX. Request 11 is the impossible one. Write the
# reason Penny gave, in your own words: which tool she would have
# needed, and that she does not have it. Leave it empty until you
# have run request 11 and read the trace.
REFUSAL_REASON = ""

# THE WHAT-BROKE-FIRST BOX. One paragraph, written last: what
# broke first in your capstone run, and what you changed because
# of it. The brief grades this paragraph, so write what actually
# happened, not what the lessons said should happen.
BROKE_FIRST = ""


# This doorway runs only when the file is run directly, so the
# check can load the boxes above without triggering a printout.
if __name__ == "__main__":
    # Print the record as it stands, so a learner can read their
    # own results file aloud — the same read-aloud test the brief
    # sets for Penny's trace.
    for key in REQUEST_KEYS:
        print(key + ": " + (RESULTS.get(key) or "(not recorded yet)"))
    print("refusal reason: " + (REFUSAL_REASON or "(not recorded yet)"))
    print("what broke first: " + (BROKE_FIRST or "(not written yet)"))
