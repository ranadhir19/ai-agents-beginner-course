#!/usr/bin/env python3
"""Penny v1 (AAB 1.05): tools inside a loop, with stopping rules.

The model asks for a tool, the code runs it, the result goes back.
New blocks are explained above them and in this stage's README.md.
The --offline demo walks the same loop with pretend tool requests,
so the loop can be studied with no key and no call.
"""

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent

ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
KEY_NAME = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-20b"

INSTRUCTIONS = (
    "You are Penny, a friendly household helper. "
    "When you need the time or an addition, ask for the tool instead "
    "of guessing. When you have enough to answer, answer in words."
)

QUESTION = "What time is it, and what is 18 plus 24?"

TEMPERATURE = 0.2

# The stopping rule: the most tool rounds one question may take.
# Removing this is the AAB 1.05 runaway exercise — done offline only.
MAX_STEPS = 5


def tool_now():
    """Tool: return the current time as words."""
    return datetime.now().strftime("It is %H:%M on %A %d %B %Y.")


def tool_add(a, b):
    """Tool: add two numbers and return the total as words."""
    return f"{a} plus {b} is {a + b}."


# The tool map: the name the model may say, beside the function that
# runs. A name not in this map is refused, never guessed at.
TOOLS = {"now": tool_now, "add": tool_add}

# The trace: one numbered line per event, printed as it happens and
# kept in a list, so a finished run can be read back step by step.
TRACE = []


def trace(event):
    TRACE.append(event)
    print(f"  [step {len(TRACE)}] {event}")


def run_tool(name, args):
    """Run one requested tool and return its result as words.

    An unknown name returns a plain refusal as data, so the model can
    react to it instead of the program crashing.
    """
    if name not in TOOLS:
        return f"I cannot run a tool called {name}."
    if name == "add":
        return TOOLS[name](args.get("a", 0), args.get("b", 0))
    return TOOLS[name]()


def run_demo():
    """Walk the loop offline with pretend tool requests.

    DEMO_REQUESTS stands in for the model: each entry is one tool
    request, in order, and after the list ends the demo answers in
    words — the same two ways the real loop can finish a round.
    """
    demo_requests = [
        ("now", {}),
        ("add", {"a": 18, "b": 24}),
        ("fly", {}),
    ]
    trace(f"question: {QUESTION}")
    results = []
    for step in range(1, MAX_STEPS + 1):
        if step > len(demo_requests):
            break
        name, args = demo_requests[step - 1]
        trace(f"model requests tool: {name} {args}")
        result = run_tool(name, args)
        trace(f"tool result: {result}")
        results.append(result)
    else:
        # The loop used every allowed step without finishing: it stops
        # and says so. This branch is what MAX_STEPS exists to reach
        # safely instead of looping forever.
        trace("stopped: ran out of steps")
        print("Penny: I ran out of steps before I could answer.")
        return 0
    print("Penny (from the tool results): " + " ".join(results))
    return 0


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


def main():
    parser = argparse.ArgumentParser(description="Penny v1")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()

    found = load_env()
    print(f".env file found: {found}")

    if args.offline:
        key = os.environ.get(KEY_NAME, "")
        print(f"penny v1: model={MODEL} key={mask(key)} max_steps={MAX_STEPS}")
        return run_demo()

    # Live mode is taught step by step in AAB 1.05 Part 3, building the
    # request-with-tools on this same loop. Until that lesson lands,
    # the offline demo is the runnable form of this stage.
    print("Live tool-calling arrives with AAB 1.05 Part 3.")
    print("Run with --offline to walk the loop and read its trace now.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
