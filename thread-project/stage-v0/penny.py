#!/usr/bin/env python3
"""Penny v0 (AAB 1.03): a one-prompt script that answers one house question.

Every block is explained in the comment above it, and line by line in
this stage's README.md, under the course's Beginner Code Rule.
"""

# `argparse` reads the switches typed after the file name (--offline).
import argparse

# `json` turns Python values into the text format web doorways expect.
import json

# `os` reads environment values: the shelf load_env() fills from .env.
import os

# `sys` stops the program cleanly when a key is missing.
import sys

# `urllib.request` sends a web request with Python's built-in tools,
# so a raw model call needs no library and is never magic.
import urllib.request

# `Path` names files the same way on Windows, Mac and Linux.
from pathlib import Path

# The folder this script lives in; the .env file sits beside it.
HERE = Path(__file__).resolve().parent

# The starter configuration shape from AAB 0.04: the web address
# requests go to, the .env name the key is stored under, and the
# free model to ask.
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
KEY_NAME = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-20b"

# Penny's instructions (the system message): who she is, and the one
# topic she answers about at this stage.
INSTRUCTIONS = (
    "You are Penny, a friendly household helper. "
    "Answer questions about the house briefly and in plain words."
)

# The one question this stage asks. Keeping it fixed means any change
# in the answer came from a change you made, not a new question.
QUESTION = "Where do we keep the spare house key?"

# Temperature in plain words: how adventurous the word choices are.
# 0.2 is mostly steady, not robotic.
TEMPERATURE = 0.2


def load_env():
    """Read NAME=value lines from the .env file beside this script."""
    env_file = HERE / ".env"
    if not env_file.exists():
        return False
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        os.environ.setdefault(name.strip(), value.strip())
    return True


def mask(value):
    """Show that a key exists without showing it: first 3 + last 2."""
    if not value or "PASTE-YOUR" in value or len(value) <= 8:
        return "(not set)"
    return f"{value[:3]}...{value[-2:]}"


def ask_penny():
    """Send Penny's instructions and the question; return her answer."""
    key = os.environ.get(KEY_NAME, "")
    if not key or "PASTE-YOUR" in key:
        print(f"Missing key: put your free key in .env as {KEY_NAME}")
        sys.exit(1)
    # The message list: instructions first (the system role), then the
    # question (the user role). These two roles are Penny's whole world
    # at this stage.
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": QUESTION},
        ],
        "temperature": TEMPERATURE,
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    # The 60-second limit means a stuck call fails readably.
    with urllib.request.urlopen(request, timeout=60) as response:
        answer = json.loads(response.read().decode("utf-8"))
    return answer["choices"][0]["message"]["content"].strip()


def main():
    parser = argparse.ArgumentParser(description="Penny v0")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()

    found = load_env()
    print(f".env file found: {found}")

    # Offline mode prints the shape with the key masked, calls nothing.
    if args.offline:
        key = os.environ.get(KEY_NAME, "")
        print(f"penny v0: model={MODEL} key={mask(key)}")
        print(f"question: {QUESTION}")
        return 0

    print(f"Penny: {ask_penny()}")
    return 0


# Run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
