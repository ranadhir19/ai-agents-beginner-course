#!/usr/bin/env python3
"""AAB 2.03 exercise starter: memory.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 4-6): fill the load_memory box so a
memory file that is not there yet comes back as an empty memory
instead of a crash, fill the remember box so ordinary preferences
are kept and secrets are refused, and fill the forget box so one
kept thing can be removed cleanly. All scenarios are fictional.
Penny's household is invented for this course.
"""

# `json` turns a dictionary into text for a file, and back again.
# Purpose: the memory file must be readable by a person with any
# text editor, not only by this program.
import json

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the memory file must be found beside this file wherever
# the course folder lives, not only on one person's machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads and writes the memory file
# here, so the exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the memory file.
# Purpose: one name, written once, so the code, the check and the
# learner are always talking about the same file.
MEMORY_NAME = "penny_memory.json"

# GIVEN AND FIXED - do not edit. The names of things Penny must
# never keep, however politely she is asked. A key whose name
# contains one of these words is a secret, not a preference.
# Purpose: the rule about what never gets kept lives in one
# visible place the learner can read and argue with - the lesson
# is that a person, not the model, decides this list.
NEVER_KEEP_WORDS = ("password", "api_key", "secret", "door_code", "card_number")


# YOUR BOX 1: load the memory dictionary stored at the given
# path and always return data. When the file exists and holds a
# JSON dictionary, return {"ok": True, "memory": that
# dictionary}. When the file does not exist yet, return
# {"ok": True, "memory": {}} - a first run is not an error.
# It must never raise.
# Purpose: the model starts every call blank; the code carries
# the memory. On Penny's very first run there is no file, and
# that must be a normal beginning, not a crash.
def load_memory(path):
    raise NotImplementedError("fill this box - see README step 4")


# YOUR BOX 2: decide whether one new thing may be kept, and keep
# it when it may. The arguments are the memory dictionary, the
# name of the thing, and its value. When the name contains any
# word from NEVER_KEEP_WORDS (in any letter case), return
# {"ok": False, "error": a plain sentence saying that kind of
# thing is never kept} and do NOT change the dictionary. For any
# other name, store the value in the dictionary under that name
# and return {"ok": True}. It must never raise.
# Purpose: memory is a decision, not a sponge. What Penny keeps,
# she keeps on every future run, for anyone who reads the file -
# so the refusing happens here, before anything is written down.
def remember(memory, name, value):
    raise NotImplementedError("fill this box - see README step 5")


# YOUR BOX 3: remove one kept thing from the memory dictionary.
# When the name is there, delete it and return {"ok": True}.
# When it is not there, return {"ok": True} as well - being
# asked to forget something already forgotten is not an error.
# It must never raise.
# Purpose: keeping is only half of memory. The household must be
# able to take a thing back - a preference that changed, or a
# thing that should never have been kept in the first place.
def forget(memory, name):
    raise NotImplementedError("fill this box - see README step 6")


# GIVEN AND FIXED - do not edit. Save the memory dictionary to
# the given path as readable JSON text.
# Purpose: the file is the long-term memory. It is written in a
# shape a person can open, read, and edit by hand - that
# inspectability is the whole design, and it is why the learner
# can delete a kept thing with nothing but a text editor.
def save_memory(path, memory):
    path.write_text(json.dumps(memory, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    return {"ok": True}


def main():
    # Load whatever Penny remembers from earlier runs - or an
    # empty memory on the first run - and say how much she holds.
    loaded = load_memory(HERE / MEMORY_NAME)
    memory = loaded["memory"]
    print(f"Penny remembers {len(memory)} thing(s) from earlier runs.")
    for name in sorted(memory):
        print(" -", name, "=", memory[name])
    # Keep one ordinary preference, in the open, where the
    # household can see it and take it back.
    kept = remember(memory, "bin_day", "Thursday")
    print("Keeping bin_day:", "kept." if kept["ok"] else kept["error"])
    # Try to keep one secret, and watch the refusal: nothing is
    # stored, and the reason is said out loud.
    refused = remember(memory, "door_code", "4815")
    print("Keeping door_code:", "kept." if refused["ok"] else refused["error"])
    # Save what survived the decisions, so the next run - a
    # separate run, on another day - starts from this memory.
    save_memory(HERE / MEMORY_NAME, memory)
    print("Memory saved to", MEMORY_NAME)
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
