#!/usr/bin/env python3
"""AAB 1.03 exercise starter: change Penny's answers by changing
nothing but her instructions.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 1-5): replace the placeholder in the
INSTRUCTIONS_B box with instructions of your own, run this file
offline to see that only the system line moved, then run it live to
see the answers move. All scenarios are fictional.
"""

# `argparse` reads the switches typed after the file name (--offline).
# Purpose: without it, there is no free way to prove the message lists
# differ before spending a real model call.
import argparse

# `json` turns Python values into the text format web doorways expect.
# Purpose: without it, the script cannot build the body a model
# doorway accepts, or read the answer back out of its reply.
import json

# `os` reads environment values: the shelf load_env() fills from .env.
# Purpose: without it, the key would have to be written in the code -
# the one rule this course never breaks.
import os

# `sys` stops the program cleanly when a key is missing, and carries
# the exit code back to the terminal.
# Purpose: without it, a missing key becomes a confusing crash halfway
# through a call instead of a plain message.
import sys

# `urllib.request` sends a web request with Python's built-in tools.
# Purpose: without it, a learner would need a library before seeing
# that a model call is just a web request - nothing here is magic.
import urllib.request

# `Path` names files the same way on Windows, Mac and Linux.
# Purpose: without it, finding the .env file beside this script would
# differ on every computer.
from pathlib import Path

# The folder this script lives in; the .env file sits beside it.
# Purpose: without it, the script only finds .env when it is run from
# one exact folder.
HERE = Path(__file__).resolve().parent

# The starter configuration shape from AAB 0.04: the web address
# requests go to, the .env name the key is stored under, and the
# free model to ask. These are fixed for this exercise.
# Purpose: without one fixed shape, a changed answer could have come
# from a changed doorway or model, and the experiment would prove
# nothing.
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
KEY_NAME = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-20b"

# Penny's original instructions (the system message), copied word for
# word from Penny v0. This box is GIVEN and fixed - do not edit it.
# Purpose: without a fixed starting point, there is nothing to compare
# your rewritten instructions against.
INSTRUCTIONS_A = (
    "You are Penny, a friendly household helper. "
    "Answer questions about the house briefly and in plain words."
)

# YOUR INSTRUCTIONS go in this box. Replace the placeholder with your
# own rewritten instructions for Penny - at least six words, and
# different from INSTRUCTIONS_A above. Change nothing else in this
# file: the question, the temperature, and the model stay fixed.
# Purpose: without your own instructions here, there is no second
# version to compare, and the check has nothing of yours to judge.
INSTRUCTIONS_B = "REPLACE-WITH-YOUR-INSTRUCTIONS"

# The one fixed question both versions answer, word for word from
# Penny v0. This box is GIVEN and fixed - do not edit it.
# Purpose: without a fixed question, a different answer could have
# come from a different question, not from your instructions.
QUESTION = "Where do we keep the spare house key?"

# Temperature in plain words: how adventurous the word choices are.
# 0.2 is mostly steady, not robotic. This value is fixed here.
# Purpose: without holding it fixed, livelier or steadier wording
# could be mistaken for an effect of your instructions.
TEMPERATURE = 0.2


# This doorway-block defines load_env: it reads NAME=value lines from
# the .env file beside this script and places them on the environment
# shelf, skipping blank lines and notes.
# Purpose: without it, keys saved in .env never reach the program, and
# the live run below would report a missing key every time.
def load_env():
    # Name the .env file beside this script.
    # Purpose: without this exact path, the reader below would look in
    # whatever folder the terminal happens to be standing in.
    env_file = HERE / ".env"
    # If there is no .env file, say so by returning False and stop.
    # Purpose: without this guard, a missing file becomes a crash
    # instead of a plain yes-or-no answer the caller can print.
    if not env_file.exists():
        return False
    # Read the file one line at a time.
    # Purpose: without the loop, only the first line would be read and
    # a key on any later line would be missed.
    for line in env_file.read_text(encoding="utf-8").splitlines():
        # Trim stray spaces from the ends of the line.
        # Purpose: without it, a name with a trailing space would never
        # match the name the program asks for.
        line = line.strip()
        # Skip blank lines, notes starting with #, and lines with no =.
        # Purpose: without this skip, a note or blank line would be
        # mistaken for a setting and could break the reader.
        if not line or line.startswith("#") or "=" not in line:
            continue
        # Split each remaining line into its name and its value at =.
        # Purpose: without the split, the program cannot tell which
        # part is the name to store and which part is the secret.
        name, value = line.split("=", 1)
        # Store the pair on the shelf only if that name is not set yet.
        # Purpose: without setdefault, a value already set on the
        # computer would be silently overwritten by the file.
        os.environ.setdefault(name.strip(), value.strip())
    # Report that the file was found and read.
    # Purpose: without this return, the caller cannot print whether a
    # .env file was found at all.
    return True


# This doorway-block defines mask: it shows that a key exists without
# showing the key itself - first 3 characters and last 2 only.
# Purpose: without it, proving a key is loaded would mean printing
# the key, and printing a key is a leak.
def mask(value):
    # A missing, placeholder, or very short value counts as not set.
    # Purpose: without this test, a placeholder would be dressed up
    # to look like a real, working key.
    if not value or "PASTE-YOUR" in value or len(value) <= 8:
        return "(not set)"
    # Show only the two safe ends of the key.
    # Purpose: without this trimmed shape, the full secret would
    # appear on screen and in any screenshot of the run.
    return f"{value[:3]}...{value[-2:]}"


# This doorway-block defines build_messages: it builds the message
# list for one set of instructions - the system message first, then
# the fixed user question - and returns that list.
# Purpose: without this one builder shared by both versions, the two
# lists could be built differently, and the experiment would no
# longer change only the instructions.
def build_messages(instructions):
    # Return a list of two messages, in order: role system carrying
    # the instructions given in, then role user carrying QUESTION.
    # Purpose: without both roles in this order, Penny would have
    # either no job description or no task to answer.
    return [
        {"role": "system", "content": instructions},
        {"role": "user", "content": QUESTION},
    ]


# This doorway-block defines ask: it sends one message list to the
# model doorway with the fixed model and temperature, and returns
# the answer words from the reply.
# Purpose: without it, the live run would have to repeat the whole
# sending recipe twice, once per version, and the copies could drift.
def ask(messages):
    # Read the key from the environment shelf.
    # Purpose: without it, the doorway has no proof of who is calling
    # and refuses the call.
    key = os.environ.get(KEY_NAME, "")
    # Stop plainly if the key is missing or still a placeholder.
    # Purpose: without this stop, a missing key becomes a confusing
    # doorway error instead of a fix you can read.
    if not key or "PASTE-YOUR" in key:
        print(f"Missing key: put your free key in .env as {KEY_NAME}")
        sys.exit(1)
    # Pack the body: the fixed model, the message list given in, and
    # the fixed temperature.
    # Purpose: without all three, the doorway cannot know which model
    # to ask, what to ask it, or how steady its wording should be.
    body = {
        "model": MODEL,
        "messages": messages,
        "temperature": TEMPERATURE,
    }
    # Build the web request: the doorway address, the body as JSON
    # bytes, the key in the Authorization header, and POST as method.
    # Purpose: without the header the doorway refuses the call, and
    # without JSON bytes it cannot read the body at all.
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    # Send the request with a 60-second limit and read the reply.
    # Purpose: without the limit, a stuck call hangs forever instead
    # of failing in a way you can read and fix.
    with urllib.request.urlopen(request, timeout=60) as response:
        answer = json.loads(response.read().decode("utf-8"))
    # Return only the answer words, trimmed of stray spaces.
    # Purpose: without this path into the reply, the script would
    # print raw reply data instead of Penny's answer.
    return answer["choices"][0]["message"]["content"].strip()


# This doorway-block defines main: it reads any --offline switch,
# loads .env, and then either prints both message lists (offline) or
# asks both versions and prints both answers (live).
# Purpose: without it, the definitions above would sit unused and
# running this file would show nothing at all.
def main():
    # Build the switch reader and give this program its name line.
    # Purpose: without it, the --offline switch typed after the file
    # name would be ignored.
    parser = argparse.ArgumentParser(description="AAB 1.03 talk experiment")
    # Add the --offline switch as a yes-or-no flag.
    # Purpose: without it, there is no free proof run that calls
    # nothing and needs no key.
    parser.add_argument("--offline", action="store_true")
    # Read the switches the learner actually typed.
    # Purpose: without this line, the flag above is defined but never
    # looked at.
    args = parser.parse_args()

    # Load .env and keep whether it was found, so it can be printed.
    # Purpose: without loading first, the live branch below would
    # look for a key that was never placed on the shelf.
    found = load_env()
    # Print whether the .env file was found beside this script.
    # Purpose: without this line, a missing .env would be invisible
    # until the live call failed for a hidden reason.
    print(f".env file found: {found}")

    # Offline branch: print both message lists and call nothing.
    # Purpose: without it, seeing that only the system line differs
    # would cost a real model call every time.
    if args.offline:
        # Print the masked key state, so the setup is visible safely.
        # Purpose: without mask, this proof line would either hide the
        # key state entirely or leak the key itself.
        key = os.environ.get(KEY_NAME, "")
        print(f"talk: model={MODEL} key={mask(key)} temperature={TEMPERATURE}")
        # Print version A's full message list.
        # Purpose: without it, there is no starting list to compare
        # version B against, line by line.
        print("A messages:")
        print(build_messages(INSTRUCTIONS_A))
        # Print version B's full message list.
        # Purpose: without it, the learner cannot see with their own
        # eyes that only the system content moved.
        print("B messages:")
        print(build_messages(INSTRUCTIONS_B))
        # Finish successfully: the offline proof is complete.
        # Purpose: without this return, the program would fall through
        # into the live branch and spend a call anyway.
        return 0

    # Live branch, version A: ask with the original instructions and
    # print the answer under its label.
    # Purpose: without it, there is no original answer to compare the
    # new answer against.
    print(f"A (original instructions): {ask(build_messages(INSTRUCTIONS_A))}")
    # Live branch, version B: ask with your instructions and print
    # the answer under its label.
    # Purpose: without it, the whole point of the exercise - that the
    # answer moved when only the instructions moved - stays unseen.
    print(f"B (your instructions): {ask(build_messages(INSTRUCTIONS_B))}")
    # Finish successfully once both answers have printed.
    # Purpose: without an explicit success code, the terminal cannot
    # tell a finished run from a failed one.
    return 0


# Standard doorway: run main() only when this file is run directly.
# Purpose: without it, the check could not load this file's boxes and
# builder without the experiment running while it works.
if __name__ == "__main__":
    sys.exit(main())
