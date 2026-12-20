#!/usr/bin/env python3
"""Penny stage v1.3 (AAB 2.03): memory - preferences kept across
separate runs, in a file the household can inspect and edit.

Every line is explained in the comment above it, under the
course's Beginner Code Rule: what the line does, and why it is
there. This stage is offline: the API call is rehearsed with a
practice stand-in so the failure shapes can be read without the
network, and the demonstration notes file is written by Penny
herself into a throwaway folder. All scenarios are fictional.
Penny's household is invented for this course.
"""

# `datetime` supplies the current time for the clock tool.
from datetime import datetime

# `json` turns the memory dictionary into file text, and back.
# Purpose: the memory file stays readable by a person, in any
# text editor - that inspectability is the design of this stage.
import json

# `sys` carries the exit code back to the terminal.
import sys

# `tempfile` gives the demonstration a throwaway folder, so this
# stage never creates or deletes files in the learner's project.
import tempfile

# `Path` names files in a way that works on every system.
from pathlib import Path


# Penny's earlier tools, unchanged from stage v1.1.
# Purpose: a new stage adds reach; it does not rewrite what works.
def now():
    return datetime.now().strftime("%H:%M")


def add(a, b):
    return a + b


def list_lookup(item):
    shopping = {"milk": "fridge notes, top", "eggs": "fridge notes, middle"}
    return shopping.get(item, "not on the list")


# NEW IN v1.2: read the household notes file and always return
# data. A missing file is a polite error result naming the file.
# Purpose: the notes live outside the program now, and the real
# world is allowed to misplace them.
def read_notes(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
        return {"ok": True, "result": text.splitlines()}
    except FileNotFoundError:
        return {"ok": False, "error": f"I could not find the notes file named {Path(path).name}."}
    except OSError:
        return {"ok": False, "error": f"The notes file named {Path(path).name} could not be read."}


# NEW IN v1.2: a practice stand-in for the API call the lesson
# makes live. It returns one fixed answer dictionary.
# Purpose: the survival pattern is the lesson; the network is not.
def practice_fetch():
    return {"fact": "The household bin goes out on Thursday evening."}


# NEW IN v1.2: call a fetch function once and always return data.
# A timeout and a refusal (None) both become error results.
# Purpose: somebody else's computer can be slow or unwilling;
# neither may crash Penny.
def check_api(fetch):
    try:
        answer = fetch()
    except TimeoutError:
        return {"ok": False, "error": "The other side took too long to answer, so I have no fact yet."}
    if answer is None:
        return {"ok": False, "error": "The other side said no to that request, so I have no fact."}
    return {"ok": True, "result": answer}


# NEW IN v1.3: the never-keep list. A name containing one of
# these words is a secret, not a preference.
# Purpose: what Penny may keep is a person's decision, written
# in one visible place - not something the model improvises.
NEVER_KEEP_WORDS = ("password", "api_key", "secret", "door_code", "card_number")


# NEW IN v1.3: load the long-term memory file and always return
# data. No file yet returns an empty memory: a first run is a
# beginning, not an error.
# Purpose: the model starts every call blank; this file is how
# anything survives from one run to the next.
def load_memory(path):
    if not Path(path).exists():
        return {"ok": True, "result": {}}
    return {"ok": True, "result": json.loads(Path(path).read_text(encoding="utf-8"))}


# NEW IN v1.3: save the memory dictionary as readable JSON.
# Purpose: the next run - a separate run, on another day - reads
# exactly this file, so what is saved here is what Penny holds.
def save_memory(path, memory):
    Path(path).write_text(json.dumps(memory, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {"ok": True, "result": "saved"}


# NEW IN v1.3: keep one preference, or refuse one secret.
# A refused secret is NOT stored, and the reason is returned as
# data the model can pass on in plain words.
# Purpose: memory is a decision, not a sponge - the refusing
# happens before anything is written down.
def remember(memory, name, value):
    lowered = name.lower()
    if any(word in lowered for word in NEVER_KEEP_WORDS):
        return {"ok": False, "error": "That kind of thing is a secret, and Penny never keeps secrets in her memory file."}
    memory[name] = value
    return {"ok": True, "result": f"Kept {name}."}


# NEW IN v1.3: take one kept thing back. Forgetting a name that
# is not there is still a success.
# Purpose: keeping is only half of memory; the household can
# always change its mind, or cure a thing wrongly kept.
def forget(memory, name):
    memory.pop(name, None)
    return {"ok": True, "result": f"Forgot {name}."}


# The proper definitions: the earlier cards, plus the memory
# cards. Purpose: the model chooses from these words, so each
# new card says what its tool does and when to use it - and the
# remember card says, in the open, that secrets are refused.
TOOL_DEFINITIONS = [
    {"name": "now", "description": "Use when the household asks what time it is now. Takes no arguments.", "parameters": {"properties": {}, "required": []}},
    {"name": "add", "description": "Use to add two numbers together, for example quantities or prices. Requires both numbers.", "parameters": {"properties": {"a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a", "b"]}},
    {"name": "list_lookup", "description": "Use to look up where an item is recorded on the household shopping list. Requires the item name.", "parameters": {"properties": {"item": {"type": "string"}}, "required": ["item"]}},
    {"name": "read_notes", "description": "Use to read the household notes file. Requires the path to the notes file. A missing file comes back as an error result, not a crash.", "parameters": {"properties": {"path": {"type": "string"}}, "required": ["path"]}},
    {"name": "household_fact", "description": "Use to fetch one household fact from the practice service. Takes no arguments. A slow or refusing service comes back as an error result.", "parameters": {"properties": {}, "required": []}},
    {"name": "remember", "description": "Use to keep one household preference in long-term memory so later runs can use it. Requires the preference name and its value. Secrets are refused and never stored.", "parameters": {"properties": {"memory": {"type": "object"}, "name": {"type": "string"}, "value": {"type": "string"}}, "required": ["memory", "name", "value"]}},
    {"name": "forget", "description": "Use to remove one kept preference from long-term memory when the household takes it back. Requires the memory and the preference name.", "parameters": {"properties": {"memory": {"type": "object"}, "name": {"type": "string"}}, "required": ["memory", "name"]}},
]

# The dispatch table: the v1.1 tools, the notes reader, and the
# fact tool wired to the practice stand-in.
TOOLS = {"now": now, "add": add, "list_lookup": list_lookup,
         "read_notes": read_notes,
         "household_fact": lambda: check_api(practice_fetch),
         "remember": remember, "forget": forget}


# Handle one request and always return data, never raise.
# Purpose: read_notes and check_api already return result-shaped
# dictionaries; when one of those comes back, it is passed
# through as it stands instead of being wrapped a second time.
def handle_request(name, arguments):
    if name not in TOOLS:
        return {"ok": False, "error": f"There is no tool called {name}. The tools are: now, add, list_lookup, read_notes, household_fact, remember, forget."}
    try:
        result = TOOLS[name](**arguments)
    except TypeError:
        return {"ok": False, "error": f"The {name} tool was called with the wrong arguments: {arguments}."}
    if isinstance(result, dict) and "ok" in result:
        return result
    return {"ok": True, "result": result}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        # Penny writes her own demonstration notes, then reads
        # them back through the tool - and then asks for a file
        # that is not there, on purpose.
        notes_path = Path(tmp) / "household_notes.txt"
        notes_path.write_text("Bin goes out on Thursday evening.\nMilk is low.\n", encoding="utf-8")
        requests = [
            ("read_notes", {"path": str(notes_path)}),
            ("read_notes", {"path": str(Path(tmp) / "missing_notes.txt")}),
            ("household_fact", {}),
            ("add", {"a": 18, "b": 24}),
        ]
        for name, arguments in requests:
            print(name, arguments, "->", handle_request(name, arguments))
        # Memory, across two runs in one demonstration: run one
        # keeps a preference and is refused a secret; the memory
        # is saved; run two loads the same file and reads back
        # only what was allowed to be kept.
        memory_path = Path(tmp) / "penny_memory.json"
        memory = load_memory(memory_path)["result"]
        print("remember bin_day ->", handle_request("remember", {"memory": memory, "name": "bin_day", "value": "Thursday"}))
        print("remember door_code ->", handle_request("remember", {"memory": memory, "name": "door_code", "value": "4815"}))
        save_memory(memory_path, memory)
        next_run_memory = load_memory(memory_path)["result"]
        print("next run remembers:", next_run_memory)
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
