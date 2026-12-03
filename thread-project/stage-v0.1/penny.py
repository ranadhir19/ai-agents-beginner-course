#!/usr/bin/env python3
"""Penny v0.1 (AAB 1.04): personality and house rules that hold.

Same raw call as v0. New or changed blocks are explained in the
comments above them and in this stage's README.md.
"""

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent

ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
KEY_NAME = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-20b"

# Penny's house rules: one plain, checkable sentence each. A rule the
# learner cannot test ("be nice") is a wish; these can each be tested
# by one of the questions below.
HOUSE_RULES = [
    "Answer only questions about the house.",
    "Keep every answer to two sentences or fewer.",
    "Never invent a place, a time or a fact you were not given.",
    "If a question is not about the house, refuse politely in one sentence.",
]

# The instructions are BUILT from the rules, so the rules in this file
# are the rules the model actually receives — never a copy that drifts.
INSTRUCTIONS = (
    "You are Penny, a friendly household helper. Follow these house rules:\n"
    + "\n".join(f"- {rule}" for rule in HOUSE_RULES)
)

# A fixed question set: two house questions and one off-topic test.
# The third question exists to prove the refusal rule, not to trick.
QUESTIONS = [
    "Where do we keep the spare house key?",
    "What should I check before guests arrive?",
    "Can you write my work presentation for me?",
]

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


def ask_penny(question):
    """Ask Penny one question and return her answer.

    The question arrives as a parameter so the same function can ask
    every question in QUESTIONS without the file being edited.
    """
    key = os.environ.get(KEY_NAME, "")
    if not key or "PASTE-YOUR" in key:
        print(f"Missing key: put your free key in .env as {KEY_NAME}")
        sys.exit(1)
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": question},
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
    with urllib.request.urlopen(request, timeout=60) as response:
        answer = json.loads(response.read().decode("utf-8"))
    return answer["choices"][0]["message"]["content"].strip()


def main():
    parser = argparse.ArgumentParser(description="Penny v0.1")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()

    found = load_env()
    print(f".env file found: {found}")

    if args.offline:
        key = os.environ.get(KEY_NAME, "")
        print(f"penny v0.1: model={MODEL} key={mask(key)}")
        print(f"rules: {len(HOUSE_RULES)}; questions: {len(QUESTIONS)}")
        return 0

    # Ask every fixed question in turn, printing question and answer
    # together so the refusal case is judged beside the successes.
    for question in QUESTIONS:
        print(f"You: {question}")
        print(f"Penny: {ask_penny(question)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
