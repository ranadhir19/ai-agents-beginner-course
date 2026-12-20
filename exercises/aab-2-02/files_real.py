#!/usr/bin/env python3
"""AAB 2.02 exercise starter: files, APIs and the real world.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 4-5): fill the read_notes box so a
missing file comes back as a polite error result instead of a
crash, and fill the check_api box so a slow or refusing API also
comes back as data. All scenarios are fictional. Penny's household
is invented for this course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the notes file must be found beside this file wherever
# the course folder lives, not only on one person's machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads the notes file from here, so
# the exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the notes file.
# Purpose: one name, written once, so the code, the check and the
# learner are always talking about the same file.
NOTES_NAME = "household_notes.txt"


# GIVEN AND FIXED - do not edit. A practice stand-in for the API
# call the lesson makes live. It returns one fixed answer
# dictionary, the way a real API returns its answer as data.
# Purpose: the exercise must practise surviving failure without
# needing the network, a key, or anyone else's service to be up.
# The lesson itself makes the real call; this stand-in only
# rehearses the shape of the answer.
def practice_fetch():
    return {"fact": "The household bin goes out on Thursday evening."}


# YOUR BOX 1: read the notes file at the given path and always
# return data. When the file exists, return {"ok": True,
# "lines": a list of its lines, without the newline characters}.
# When it does not exist, return {"ok": False, "error": a plain
# sentence naming the file that could not be found}. It must
# never raise.
# Purpose: files go missing in the real world - renamed, moved,
# not yet created. An agent that crashes on a missing file has
# failed at the exact moment it was needed.
def read_notes(path):
    raise NotImplementedError("fill this box - see README step 4")


# YOUR BOX 2: call the given fetch function once and always
# return data. When fetch returns a dictionary, return
# {"ok": True, "answer": that dictionary}. When fetch raises
# TimeoutError, return {"ok": False, "error": a plain sentence
# saying the other side took too long}. When fetch returns None
# - the other side said no - return {"ok": False, "error": a
# plain sentence saying the request was refused}. It must never
# raise.
# Purpose: an API is somebody else's computer. It can be slow,
# busy, or unwilling, and none of those is a reason for Penny
# to die mid-conversation.
def check_api(fetch):
    raise NotImplementedError("fill this box - see README step 5")


def main():
    # Read the notes file that ships with this exercise and say,
    # politely, whatever the result is - found or missing.
    notes = read_notes(HERE / NOTES_NAME)
    if notes["ok"]:
        print(f"Notes found: {len(notes['lines'])} line(s).")
        for line in notes["lines"]:
            print(" -", line)
    else:
        print("Notes not read:", notes["error"])
    # Ask the practice API stand-in for its fact, in the same
    # spirit: whatever comes back, it comes back as data.
    reply = check_api(practice_fetch)
    if reply["ok"]:
        print("Household fact:", reply["answer"]["fact"])
    else:
        print("Fact not fetched:", reply["error"])
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
