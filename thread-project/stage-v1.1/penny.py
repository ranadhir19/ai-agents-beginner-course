#!/usr/bin/env python3
"""Penny stage v1.1 (AAB 2.01): proper tool definitions, and errors
returned as data instead of a crash.

Every line is explained in the comment above it, under the course's
Beginner Code Rule: what the line does, and why it is there. This
stage is offline: the tool requests below are fixed, so a learner
can read the whole pattern without a model call or a key. All
scenarios are fictional. Penny's household is invented for this
course.
"""

# `datetime` supplies the current time for the clock tool.
from datetime import datetime

# `sys` carries the exit code back to the terminal.
import sys


# Penny's three tools, each as a plain function first.
# Purpose: a definition describes a tool; the function is the tool.
def now():
    return datetime.now().strftime("%H:%M")


def add(a, b):
    return a + b


def list_lookup(item):
    shopping = {"milk": "fridge notes, top", "eggs": "fridge notes, middle"}
    return shopping.get(item, "not on the list")


# The proper definitions: one card per tool, written for the model.
# Purpose: the model chooses from these words, so each description
# says what the tool does and when to use it.
TOOL_DEFINITIONS = [
    {"name": "now", "description": "Use when the household asks what time it is now. Takes no arguments.", "parameters": {"properties": {}, "required": []}},
    {"name": "add", "description": "Use to add two numbers together, for example quantities or prices. Requires both numbers.", "parameters": {"properties": {"a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a", "b"]}},
    {"name": "list_lookup", "description": "Use to look up where an item is recorded on the household shopping list. Requires the item name.", "parameters": {"properties": {"item": {"type": "string"}}, "required": ["item"]}},
]

# The dispatch table: tool name to the function that does the work.
TOOLS = {"now": now, "add": add, "list_lookup": list_lookup}


# Handle one request and always return data, never raise.
# Purpose: a wrong request becomes a result the model can read.
def handle_request(name, arguments):
    if name not in TOOLS:
        return {"ok": False, "error": f"There is no tool called {name}. The tools are: now, add, list_lookup."}
    try:
        return {"ok": True, "result": TOOLS[name](**arguments)}
    except TypeError:
        return {"ok": False, "error": f"The {name} tool was called with the wrong arguments: {arguments}."}


def main():
    # Fixed demonstration requests, in order, including one wrong one.
    for name, args in [("now", {}), ("add", {"a": 18, "b": 24}), ("list_lookup", {"item": "milk"}), ("unlock_door", {})]:
        print(name, args, "->", handle_request(name, args))
    return 0


if __name__ == "__main__":
    sys.exit(main())
