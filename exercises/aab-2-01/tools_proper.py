#!/usr/bin/env python3
"""AAB 2.01 exercise starter: tools done properly.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 4-5): fill the TOOL_DEFINITION box
with a proper definition for the adding tool, and fill the
handle_request box so wrong requests return an error as data
instead of raising. All scenarios are fictional. Penny's household
is invented for this course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished print
# from a failed one.
import sys


# GIVEN AND FIXED - do not edit. The hand-built adding tool from
# Phase 1: it takes two numbers and returns their sum.
# Purpose: the conversion starts from working behaviour; only the
# shape around it changes in this lesson.
def add(a, b):
    return a + b


# YOUR BOX 1: the proper definition for the adding tool.
# It must be a dictionary with three keys: "name" set to "add",
# "description" written for the model (at least 40 characters,
# saying when to use the tool), and "parameters" set to a
# dictionary naming the required number arguments "a" and "b".
# Purpose: without this card, the model is choosing a tool it
# has never been properly introduced to.
TOOL_DEFINITION = {}


# YOUR BOX 2: handle one tool request and always return data.
# A good request ("add" with both arguments) returns
# {"ok": True, "result": the sum}. A wrong request - an unknown
# tool name, or a missing argument - returns {"ok": False,
# "error": a plain sentence saying what went wrong}. It must
# never raise.
# Purpose: a crash ends the conversation; an error returned as
# data lets the model react, explain, or ask again.
def handle_request(name, arguments):
    raise NotImplementedError("fill this box - see README steps 4-5")


def main():
    # Print the given tool working, before any definition exists.
    print("add(18, 24) =", add(18, 24))
    print("Definition so far:", TOOL_DEFINITION or "(empty - your Box 1)")
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
