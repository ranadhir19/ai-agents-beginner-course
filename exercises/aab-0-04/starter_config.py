#!/usr/bin/env python3
"""The course starter configuration: one shape that talks to a model.

Loads keys from the .env file beside this script, then either prints the
configuration with the keys masked (--offline) or asks the starter
question of one provider's free model. Every block is explained in the
comment above it, under the course's Beginner Code Rule.
"""

# `argparse` reads the switches you type after the file name
# (--provider, --offline) and turns them into values this program can
# use. Without it, choosing a provider would mean editing the code.
import argparse

# `json` turns Python values into the text format web doorways expect,
# and turns their answers back. Every model call in the course uses it.
import json

# `os` is how a program reads environment values — the shelf where
# load_env() below puts the values from your .env file.
import os

# `sys` lets this program stop with a clear exit code when a key is
# missing, instead of crashing halfway through a call.
import sys

# `urllib.request` is Python's built-in way of sending a web request.
# Using the built-in tool is deliberate: a raw model call needs no
# library, and seeing it raw means no toolkit later is magic.
import urllib.request

# `Path` names files the same way on Windows, Mac and Linux.
from pathlib import Path

# The folder this script lives in. The .env file sits beside it, and
# finding it relative to this script means the configuration works
# wherever you cloned the course.
HERE = Path(__file__).resolve().parent

# The two providers, written as data. Each block names the endpoint
# (the web address requests go to), the .env name its key is stored
# under, and the model to ask. Adding a provider is adding a block.
CONFIG = {
    "groq": {
        "endpoint": "https://api.groq.com/openai/v1/chat/completions",
        "key_name": "GROQ_API_KEY",
        "model": "openai/gpt-oss-20b",
    },
    "gemini": {
        "endpoint": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        "key_name": "GEMINI_API_KEY",
        "model": "gemini-flash-latest",
    },
}

# The starter question, asked of every provider so the answers can be
# compared like for like.
QUESTION = "In one sentence, what is an AI agent?"

# Temperature, in plain words: how adventurous the model's word choices
# are. 0 is steady and repeatable; higher is more varied. The course
# starts at 0.2 — mostly steady, not robotic.
TEMPERATURE = 0.2


def load_env():
    """Read NAME=value lines from the .env file beside this script."""
    # If there is no .env file there is nothing to load; the caller
    # decides whether that is fatal (live mode) or just reportable.
    env_file = HERE / ".env"
    if not env_file.exists():
        return False
    # Read the file one line at a time. Blank lines and lines starting
    # with # are notes for humans, not values, so they are skipped.
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        # Split each kept line at its first equals sign: the name on
        # the left, the value on the right. setdefault means a value
        # already set by the system itself wins over the file.
        name, value = line.split("=", 1)
        os.environ.setdefault(name.strip(), value.strip())
    return True


def mask(value):
    """Show that a key exists without showing the key: first 3 + last 2."""
    # Short or placeholder values are reported as not-set rather than
    # partially revealed — masking must never leak a short secret.
    if not value or "PASTE-YOUR" in value or len(value) <= 8:
        return "(not set)"
    return f"{value[:3]}...{value[-2:]}"


def ask(provider):
    """Send the starter question to one provider and return its answer."""
    cfg = CONFIG[provider]
    # The key is read at call time from the environment shelf, so it
    # never appears in this file or in the request's address.
    key = os.environ.get(cfg["key_name"], "")
    if not key or "PASTE-YOUR" in key:
        print(f"Missing key: put your free key in .env as {cfg['key_name']}")
        sys.exit(1)
    # The request body: the model to use, the conversation so far (one
    # message, from the user, holding the starter question), and the
    # temperature. This is the whole shape every later lesson reuses.
    body = {
        "model": cfg["model"],
        "messages": [{"role": "user", "content": QUESTION}],
        "temperature": TEMPERATURE,
    }
    # The request itself: the endpoint as its address, the body turned
    # into JSON text and then into bytes (the form web doorways move
    # data in), and two headers — labels attached to the request. The
    # Authorization header carries the key; the Content-Type header
    # says the body is JSON.
    request = urllib.request.Request(
        cfg["endpoint"],
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    # Send it and read the answer. The 60-second limit means a stuck
    # call fails with a readable error instead of hanging forever.
    with urllib.request.urlopen(request, timeout=60) as response:
        answer = json.loads(response.read().decode("utf-8"))
    # Both providers used here answer in the same shape: a list of
    # choices, the first holding the message, the message holding the
    # words. Return just the words.
    return answer["choices"][0]["message"]["content"].strip()


def main():
    # Define the two switches. --provider picks which provider block to
    # use (groq unless told otherwise); --offline is a yes-or-no flag
    # that prints the masked configuration instead of calling.
    parser = argparse.ArgumentParser(description="Course starter configuration")
    parser.add_argument("--provider", choices=sorted(CONFIG), default="groq")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()

    # Load the .env file first: every path below depends on its values.
    found = load_env()
    print(f".env file found: {found}")

    # Offline mode: print the shape with keys masked, call nothing.
    # This is the safe way to prove the configuration loads — and the
    # mode the exercise check uses, so checking costs no free calls.
    if args.offline:
        for name, cfg in CONFIG.items():
            key = os.environ.get(cfg["key_name"], "")
            print(f"{name}: model={cfg['model']} key={mask(key)}")
        return 0

    # Live mode: ask the chosen provider and print its answer under its
    # name, so the comparison in comparison.md quotes real output.
    print(f"{args.provider}: {ask(args.provider)}")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
