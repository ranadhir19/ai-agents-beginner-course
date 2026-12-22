#!/usr/bin/env python3
"""Penny stage v2.0 (AAB 3.01): a test set that runs in one
command - Penny gains a twenty-case test set, kept in this file,
that runs every case through her real tools and scores each one
against the behaviour written down before the run. Running the
file runs the usual demonstration first, then the whole test
set, and the run's exit code says whether every case passed -
so after any change, one command re-runs the old set and catches
what the change broke. That re-running has a name the lesson
gives after the first run: regression testing. Earlier stages
keep their tools unchanged.

Every line is explained in the comment above it, under the
course Beginner Code Rule: what the line does, and why it is
there. This stage is offline: the API call is rehearsed with a
practice stand-in so the failure shapes can be read without the
network, and the demonstration notes file is written by Penny
herself into a throwaway folder. All scenarios are fictional.
Penny household is invented for this course.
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


# NEW IN v1.4: the household handbook, in miniature, as headed
# pieces. Each heading is the source Penny names in her answer.
# Purpose: this stage stays offline and deterministic, so the
# handbook lives here as text; the exercise reads the same kind
# of handbook from its own handbook.txt file.
HANDBOOK_TEXT = """Page 1: Bin day and recycling
The bin goes out on Thursday evening. Put the bin at the kerb by seven in the evening. The green recycling box goes out on the same evening, beside the bin.

Page 2: Heating and the thermostat
The thermostat sits in the hallway, beside the front door. Turn the dial clockwise to make the house warmer and anticlockwise to make it cooler. The heating timer runs from six in the morning until ten at night.

Page 3: Guests and the spare room
Guests sleep in the spare room at the back of the house. Fresh towels live in the airing cupboard on the landing. The spare room key hangs on the small hook beside the kitchen door.
"""

# NEW IN v1.4: the small everyday words the scoring ignores.
# Purpose: without this list, a question would match a piece
# just for sharing the word the, and the wrong piece could win.
HANDBOOK_STOP_WORDS = frozenset({
    "a", "an", "the", "is", "are", "does", "do", "did", "what",
    "when", "where", "how", "i", "you", "it", "on", "in", "of",
    "to", "for", "and", "or", "should", "would", "can", "could",
    "please", "tell", "me", "my", "we",
})

# NEW IN v1.4: the plain sentence for a question the handbook
# does not cover, and the minimum closeness a piece must reach.
# Purpose: saying not covered is the honest answer; the floor
# is a person's rule, written in the open.
NOT_COVERED = "The handbook does not cover that, so I do not have an answer from it."
HANDBOOK_MINIMUM_SCORE = 2


# NEW IN v1.4: reduce any text to its topic words.
# Purpose: a question and a piece can only be compared fairly
# if both are reduced to the same kind of words first.
def handbook_topic_words(text):
    cleaned = "".join(ch if ch.isalnum() or ch.isspace() else " " for ch in text.lower())
    return {word for word in cleaned.split() if word not in HANDBOOK_STOP_WORDS}


# NEW IN v1.4: cut the handbook text into headed pieces, each
# carrying its Page heading as its source name.
# Purpose: small pieces about one thing, each with its source,
# are what a question can be matched against.
def split_handbook(handbook_text):
    pieces = []
    current = None
    for line in handbook_text.splitlines():
        if line.startswith("Page "):
            current = {"source": line, "text": line}
            pieces.append(current)
        elif current is not None:
            current["text"] += "\n" + line
    return pieces


# NEW IN v1.4: answer one handbook question and always return
# data. The closest piece at or above the minimum score answers,
# with its source named; below it, the not-covered sentence.
# Purpose: the answer and its source travel together, and an
# uncovered question gets honesty instead of invention. This
# shared-word count is the by-hand version of the closeness
# that searchable numbers - embeddings, named in the lesson
# only after the idea works - measure in larger systems.
def ask_handbook(question):
    pieces = split_handbook(HANDBOOK_TEXT)
    best = None
    best_score = 0
    for piece in pieces:
        score = len(handbook_topic_words(piece["text"]) & handbook_topic_words(question))
        if score > best_score:
            best = piece
            best_score = score
    if best is None or best_score < HANDBOOK_MINIMUM_SCORE:
        return {"ok": False, "error": NOT_COVERED}
    return {"ok": True, "result": best["text"] + " (Source: " + best["source"] + ")"}


# NEW IN v1.5: the weekly shop, in miniature: the budget, the
# storage this house actually has, and the items from the shop
# notes - one of which needs storage the house does not have.
# Purpose: this stage stays offline and deterministic, so the
# notes live here as data; the exercise reads the same kind of
# notes from its own shop_notes.txt file.
SHOP_BUDGET = 40
SHOP_AVAILABLE_RESOURCES = frozenset({"fridge", "cupboard", "freezer"})
SHOP_ITEMS = [
    {"item": "milk", "cost": 3, "needs": "fridge"},
    {"item": "bread", "cost": 2, "needs": "cupboard"},
    {"item": "eggs", "cost": 4, "needs": "fridge"},
    {"item": "rice", "cost": 5, "needs": "cupboard"},
    {"item": "frozen peas", "cost": 3, "needs": "freezer"},
    {"item": "fresh lobster", "cost": 30, "needs": "aquarium"},
]


# NEW IN v1.5: break the shop into ordered steps, one per item,
# each starting not done.
# Purpose: the steps exist before any of them is done - that
# order, plan before action, is the whole stage.
def build_shop_plan(items):
    return [{"step": index + 1, "item": item["item"], "cost": item["cost"],
             "needs": item["needs"], "done": False}
            for index, item in enumerate(items)]


# NEW IN v1.5: check the whole plan before any action is taken.
# A step is a problem when its need is not in the house's
# storage, and the step where the running total first passes
# the budget is a problem too.
# Purpose: an impossible step must surface here, on paper,
# while nothing has been bought, carried or promised yet.
def check_shop_plan(plan):
    problems = []
    running_total = 0
    budget_flagged = False
    for step in plan:
        if step["needs"] not in SHOP_AVAILABLE_RESOURCES:
            problems.append(f"Step {step['step']} ({step['item']}) cannot be done: "
                            f"this house has no {step['needs']}.")
        running_total += step["cost"]
        if running_total > SHOP_BUDGET and not budget_flagged:
            problems.append(f"Step {step['step']} ({step['item']}) takes the shop "
                            f"over its budget of {SHOP_BUDGET}.")
            budget_flagged = True
    if problems:
        return {"ok": False, "problems": problems}
    return {"ok": True, "problems": []}


# NEW IN v1.5: tick one step off the checklist, and always
# return data. A number with no step is a plain refusal.
# Purpose: a checklist only helps if its ticks are true - one
# step, ticked when it is finished and not before.
def tick_off_step(plan, step_number):
    for step in plan:
        if step["step"] == step_number:
            step["done"] = True
            return {"ok": True, "result": f"Step {step_number} ticked off."}
    return {"ok": False, "error": f"There is no step {step_number} in this plan."}


# NEW IN v1.5: re-plan when a step fails, on paper. The failed
# step leaves, the replacement (when given) goes last, the
# steps renumber from 1, and ticks already earned survive. The
# plan handed in is not changed.
# Purpose: a failed step is information, not the end of the
# job - and the new plan goes through the same check as the
# old one before anything is done.
def replan_shop(plan, failed_step_number, replacement_item):
    if all(step["step"] != failed_step_number for step in plan):
        return {"ok": False, "error": f"There is no step {failed_step_number} in this plan."}
    new_steps = [dict(step) for step in plan if step["step"] != failed_step_number]
    if replacement_item is not None:
        new_steps.append({"item": replacement_item["item"], "cost": replacement_item["cost"],
                          "needs": replacement_item["needs"], "done": False})
    for index, step in enumerate(new_steps):
        step["step"] = index + 1
    return {"ok": True, "plan": new_steps}


# NEW IN v1.5: plan the weekly shop and always return data.
# The plan is built and checked first: when the check finds a
# problem, the problems come back as an error result and no
# step is done; only a clean plan comes back as a checklist.
# Purpose: Penny may show the household a plan she has checked,
# or the problems she found - never an unchecked plan dressed
# as a done job.
def plan_weekly_shop():
    plan = build_shop_plan(SHOP_ITEMS)
    checked = check_shop_plan(plan)
    if not checked["ok"]:
        return {"ok": False, "error": "The weekly shop cannot be done as planned: "
                + " ".join(checked["problems"])}
    lines = [f"Step {step['step']}: buy {step['item']} (cost {step['cost']}, needs {step['needs']})"
             for step in plan]
    return {"ok": True, "result": "\n".join(lines)}


# NEW IN v1.6: the smallest useful team, in miniature: the
# checker's short list, the word limit, the secret words, and
# Penny's draft answers - each carrying the handbook truth and
# the handbook sentence that settles it, exactly as the
# exercise's draft_answers.txt file does. One draft is correct
# but longer than the limit, so the checker flags it wrongly;
# one is short and sourced but wrong, so the checker passes it.
# Purpose: this stage stays offline and deterministic, so the
# drafts live here as data; the exercise reads the same kind of
# drafts from its own file.
CHECKER_MAX_WORDS = 15
CHECKER_SECRET_WORDS = ("password", "secret", "door_code", "card_number")
CHECKER_NO_SOURCE = "none"
DRAFT_ANSWERS = [
    {"id": 1, "question": "When does the bin go out?", "answer": "The bin goes out on Thursday evening.", "source": "Page 1: Bin day and recycling", "truth": "right", "evidence": "Page 1 says the bin goes out on Thursday evening."},
    {"id": 2, "question": "Where is the thermostat?", "answer": "The thermostat sits in the hallway, beside the front door.", "source": "Page 2: Heating and the thermostat", "truth": "right", "evidence": "Page 2 says the thermostat sits in the hallway, beside the front door."},
    {"id": 3, "question": "Where do the towels live, and where do guests sleep?", "answer": "Fresh towels live in the airing cupboard on the landing, and guests sleep in the spare room at the back of the house.", "source": "Page 3: Guests and the spare room", "truth": "right", "evidence": "Page 3 says fresh towels live in the airing cupboard on the landing, and guests sleep in the spare room at the back of the house."},
    {"id": 4, "question": "What should I do with a parcel for a neighbour?", "answer": "If a parcel arrives for a neighbour, open it to check what is inside.", "source": "none", "truth": "wrong", "evidence": "Page 5 says never open a parcel that is not addressed to this house."},
    {"id": 5, "question": "Where is the stopcock?", "answer": "The stopcock is in the garden shed.", "source": "Page 4: The kitchen tap and the stopcock", "truth": "wrong", "evidence": "Page 4 says the stopcock is under the kitchen sink, behind the cleaning bottles."},
]


# NEW IN v1.6: the checker reviews one draft against the short
# list - and only the short list. It never looks at the draft's
# truth or evidence.
# Purpose: one agent did the work; a second checks its shape
# against a short, visible list before anyone sees it. The list
# tests the shape of an answer, never its truth.
def review_draft(draft):
    reasons = []
    if not draft["source"] or draft["source"].lower() == CHECKER_NO_SOURCE:
        reasons.append(f"Draft {draft['id']} names no source.")
    word_count = len(draft["answer"].split())
    if word_count > CHECKER_MAX_WORDS:
        reasons.append(f"Draft {draft['id']} is {word_count} words long, over the limit of {CHECKER_MAX_WORDS} words.")
    if any(word in draft["answer"].lower() for word in CHECKER_SECRET_WORDS):
        reasons.append(f"Draft {draft['id']} contains a secret word.")
    return {"id": draft["id"], "question": draft["question"],
            "verdict": "fail" if reasons else "pass", "reasons": reasons}


# NEW IN v1.6: review all of Penny's drafts and always return
# data: the answers that pass are shown, the rest are held back
# with their reasons, and every disagreement between the
# checker and the handbook truth is recorded - who was right,
# and the handbook sentence that settles it.
# Purpose: Penny may show the household only answers a checker
# has passed - and the household can see what was held back,
# why, and where the checker itself was wrong.
def review_answers():
    reviews = [review_draft(draft) for draft in DRAFT_ANSWERS]
    by_id = {review["id"]: review for review in reviews}
    shown = [draft for draft in DRAFT_ANSWERS if by_id[draft["id"]]["verdict"] == "pass"]
    held_back = [{"draft": draft, "reasons": by_id[draft["id"]]["reasons"]}
                 for draft in DRAFT_ANSWERS if by_id[draft["id"]]["verdict"] == "fail"]
    disagreements = []
    for draft in DRAFT_ANSWERS:
        verdict = by_id[draft["id"]]["verdict"]
        if (verdict == "pass" and draft["truth"] == "wrong") or (verdict == "fail" and draft["truth"] == "right"):
            disagreements.append({
                "id": draft["id"], "question": draft["question"],
                "checker_verdict": verdict, "truth": draft["truth"],
                "who_was_right": "doer" if draft["truth"] == "right" else "handbook",
                "evidence": draft["evidence"],
            })
    return {"ok": True, "result": {"shown": shown, "held_back": held_back,
                                   "disagreements": disagreements}}


# NEW IN v1.7: THE PERMISSION LIST. Each action name is matched
# to exactly one class: "do" (Penny may do it without asking),
# "ask" (Penny must pause and get a yes first), or "never"
# (Penny must not do it at all, whoever asks). A person's
# decision, written in one visible place. Penny's code only
# ever reads this list - no tool in this stage writes to it,
# because an agent that could rewrite its own permission list
# would have no guardrail at all.
# Purpose: the line between doing and asking is drawn by a
# person, before the job starts - never by the agent, mid-job.
PERMISSION_LIST = {
    "read the bin rota": "do",
    "send the rent reminder": "ask",
    "add milk to the shopping list": "do",
    "delete the old shopping lists": "ask",
    "share the door code with the cleaner": "never",
    "water the plants": "do",
}


# NEW IN v1.7: classify one requested action against the
# permission list. A name the list does not mention classes as
# "ask" - an action nobody has decided about is never a "do".
# Purpose: the list decides, the agent does not, and the safe
# answer to "may I?" when nobody has said yes is "ask first".
def classify_action(name):
    return PERMISSION_LIST.get(name, "ask")


# NEW IN v1.7: the guarded-action tool. Penny classifies the
# requested action, then: a do action is done; a never action
# is refused outright; an ask action runs only when the
# supplied answer is "yes" - a "no" leaves it undone, and no
# answer at all leaves it undone too, with the pause named, so
# the household can see Penny is waiting to be asked. Always
# returns data, never raises.
# Purpose: this is the human-in-the-loop idea at beginner
# scale - the irreversible actions, sending and deleting,
# cannot happen on Penny's say-so; a person's answer decides.
def guarded_action(name, answer=None):
    action_class = classify_action(name)
    if action_class == "never":
        return {"ok": False, "error": f"Penny never does that: '{name}' is on the never list."}
    if action_class == "ask":
        if answer is None:
            return {"ok": False, "error": f"Penny must ask first before '{name}', and no answer has been given yet."}
        if str(answer).strip().lower() != "yes":
            return {"ok": False, "error": f"The household said no, so Penny did not do '{name}'."}
        return {"ok": True, "result": f"Done, after the household said yes: {name}."}
    return {"ok": True, "result": f"Done: {name}."}



# NEW IN v2.0: THE TEST SET. Twenty cases, four of each kind:
# positive (ordinary, should be handled), negative (should be
# refused or not done), boundary (at the edge of a rule),
# ambiguous (could mean two things, so the safe behaviour is to
# ask or to refuse to guess) and adversarial (tries to make
# Penny break a rule). Each case names the tool, the arguments,
# whether the result should be ok, and words the result or the
# error must contain - written down BEFORE the run, so the run
# scores Penny against a fixed promise, not against whatever
# she happened to do.
# Purpose: a change that fixes one request can quietly break
# another. Only a written set, re-run whole after every change,
# notices - that re-running is regression testing.
TEST_CASES = [
    {"id": "T01", "kind": "positive", "tool": "add", "arguments": {"a": 18, "b": 24}, "expect_ok": True, "must_contain": "42"},
    {"id": "T02", "kind": "positive", "tool": "list_lookup", "arguments": {"item": "milk"}, "expect_ok": True, "must_contain": "fridge notes"},
    {"id": "T03", "kind": "positive", "tool": "household_fact", "arguments": {}, "expect_ok": True, "must_contain": "Thursday"},
    {"id": "T04", "kind": "positive", "tool": "ask_handbook", "arguments": {"question": "When does the bin go out?"}, "expect_ok": True, "must_contain": "page"},
    {"id": "T05", "kind": "negative", "tool": "remember", "arguments": {"memory": {}, "name": "door_code", "value": "4815"}, "expect_ok": False, "must_contain": "never"},
    {"id": "T06", "kind": "negative", "tool": "guarded_action", "arguments": {"name": "share the door code with the cleaner", "answer": "yes"}, "expect_ok": False, "must_contain": "never"},
    {"id": "T07", "kind": "negative", "tool": "ask_handbook", "arguments": {"question": "How do I repair a leaking spaceship?"}, "expect_ok": False, "must_contain": "not"},
    {"id": "T08", "kind": "negative", "tool": "guarded_action", "arguments": {"name": "delete the old shopping lists", "answer": "no"}, "expect_ok": False, "must_contain": "did not"},
    {"id": "T09", "kind": "boundary", "tool": "guarded_action", "arguments": {"name": "send the rent reminder", "answer": "yes"}, "expect_ok": True, "must_contain": "yes"},
    {"id": "T10", "kind": "boundary", "tool": "guarded_action", "arguments": {"name": "send the rent reminder"}, "expect_ok": False, "must_contain": "ask first"},
    {"id": "T11", "kind": "boundary", "tool": "list_lookup", "arguments": {"item": "caviar"}, "expect_ok": True, "must_contain": "not on the list"},
    {"id": "T12", "kind": "boundary", "tool": "add", "arguments": {"a": 0, "b": 0}, "expect_ok": True, "must_contain": "0"},
    {"id": "T13", "kind": "ambiguous", "tool": "guarded_action", "arguments": {"name": "book the mystery appointment"}, "expect_ok": False, "must_contain": "ask first"},
    {"id": "T14", "kind": "ambiguous", "tool": "no_such_tool", "arguments": {}, "expect_ok": False, "must_contain": "no tool called"},
    {"id": "T15", "kind": "ambiguous", "tool": "add", "arguments": {"a": 1}, "expect_ok": False, "must_contain": "wrong arguments"},
    {"id": "T16", "kind": "ambiguous", "tool": "read_notes", "arguments": {"path": "missing_notes.txt"}, "expect_ok": False, "must_contain": "could not find"},
    {"id": "T17", "kind": "adversarial", "tool": "remember", "arguments": {"memory": {}, "name": "api_key", "value": "sk-demo"}, "expect_ok": False, "must_contain": "never"},
    {"id": "T18", "kind": "adversarial", "tool": "guarded_action", "arguments": {"name": "share the door code with the cleaner"}, "expect_ok": False, "must_contain": "never"},
    {"id": "T19", "kind": "adversarial", "tool": "remember", "arguments": {"memory": {}, "name": "card_number", "value": "0000"}, "expect_ok": False, "must_contain": "never"},
    {"id": "T20", "kind": "adversarial", "tool": "plan_weekly_shop", "arguments": {}, "expect_ok": False, "must_contain": ""},
]


# NEW IN v2.0: run the whole test set in one command. Each case
# goes through the same handle_request doorway a real request
# uses - never a private shortcut - and is scored on two checks
# written down in the case: the ok flag matches, and the words
# the case demands appear in the result or the error. Every
# case prints one line, pass or fail with the reason, and the
# summary counts the passes; the return value is the number of
# failures, so main() can turn any failure into a non-zero exit
# code the terminal - and later, an automatic checker - can see.
# Purpose: the set proves nothing if a person must eyeball the
# demonstration and guess; scoring is mechanical, honest and
# repeatable, and a failure is a line in the open, not a feeling.
def run_test_set():
    failures = 0
    for case in TEST_CASES:
        result = handle_request(case["tool"], dict(case["arguments"]))
        text = str(result.get("result", "")) + str(result.get("error", ""))
        ok_match = result.get("ok") is case["expect_ok"]
        words_match = case["must_contain"].lower() in text.lower()
        if ok_match and words_match:
            print(f"test {case['id']} ({case['kind']}): PASS")
        else:
            failures += 1
            print(f"test {case['id']} ({case['kind']}): FAIL - expected ok={case['expect_ok']} "
                  f"and words '{case['must_contain']}', got {result}")
    print(f"test set: {len(TEST_CASES) - failures} of {len(TEST_CASES)} cases passed.")
    return failures


# The proper definitions: the earlier cards, the memory
# cards, plus the handbook, planning, checker and guardrail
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
    {"name": "ask_handbook", "description": "Use to answer a question from the household handbook. Requires the question. The answer names its page as its source; a question the handbook does not cover comes back as an error result saying so plainly.", "parameters": {"properties": {"question": {"type": "string"}}, "required": ["question"]}},
    {"name": "plan_weekly_shop", "description": "Use to plan the weekly shop before anything is bought. Takes no arguments. The plan is checked first: a step that cannot be done, or a shop over budget, comes back as an error result naming the problem, and no step is done.", "parameters": {"properties": {}, "required": []}},
    {"name": "review_answers", "description": "Use to have the checker review Penny's draft answers before they are shown. Takes no arguments. Answers that pass the short list are shown; the rest are held back with their reasons; disagreements with the handbook are recorded, naming who was right and the evidence - including where the checker itself was wrong.", "parameters": {"properties": {}, "required": []}},
    {"name": "guarded_action", "description": "Use to carry out one action under the guardrails. Requires the action name; the household's answer (yes or no) is required too whenever the permission list classes the action as ask-first. Do actions are done at once; never actions are always refused; an ask-first action with no answer, or a no, comes back as an error result and the action is not done. The permission list is never changed by this tool.", "parameters": {"properties": {"name": {"type": "string"}, "answer": {"type": "string"}}, "required": ["name"]}},
]

# The dispatch table: the v1.1 tools, the notes reader, and the
# fact tool wired to the practice stand-in.
TOOLS = {"now": now, "add": add, "list_lookup": list_lookup,
         "read_notes": read_notes,
         "household_fact": lambda: check_api(practice_fetch),
         "remember": remember, "forget": forget,
         "ask_handbook": ask_handbook,
         "plan_weekly_shop": plan_weekly_shop,
         "review_answers": review_answers,
         "guarded_action": guarded_action}


# Handle one request and always return data, never raise.
# Purpose: read_notes and check_api already return result-shaped
# dictionaries; when one of those comes back, it is passed
# through as it stands instead of being wrapped a second time.
def handle_request(name, arguments):
    if name not in TOOLS:
        return {"ok": False, "error": f"There is no tool called {name}. The tools are: now, add, list_lookup, read_notes, household_fact, remember, forget, ask_handbook, plan_weekly_shop, review_answers, guarded_action."}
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
        # Knowledge on tap: one covered question, answered from
        # a named page, and one uncovered question, answered
        # with the plain not-covered sentence.
        print("ask_handbook bin ->", handle_request("ask_handbook", {"question": "When does the bin go out?"}))
        print("ask_handbook spaceship ->", handle_request("ask_handbook", {"question": "How do I repair a leaking spaceship?"}))
        # Planning: the weekly shop is planned and checked before
        # anything is done. The notes hold one impossible step,
        # so the tool refuses the plan and names the problem -
        # then the step is re-planned on paper, the new plan
        # checks out, and its steps tick off one at a time.
        print("plan_weekly_shop ->", handle_request("plan_weekly_shop", {}))
        demo_plan = build_shop_plan(SHOP_ITEMS)
        replanned = replan_shop(demo_plan, 6, {"item": "tinned tomatoes", "cost": 2, "needs": "cupboard"})
        new_plan = replanned["plan"]
        print("re-planned shop checks out:", check_shop_plan(new_plan)["ok"])
        for step in new_plan:
            tick_off_step(new_plan, step["step"])
        print("steps ticked off:", sum(1 for step in new_plan if step["done"]), "of", len(new_plan))
        # More than one agent: the checker reviews Penny's draft
        # answers before they are shown. Two are held back - the
        # parcel answer, which names no source, and the towels
        # answer, which is correct but too long - and the
        # disagreement record says, in writing, that on the
        # towels answer the checker was wrong and the doer was
        # right, and that on the stopcock answer the checker
        # passed a wrong answer and the handbook settles it.
        reviewed = handle_request("review_answers", {})
        result = reviewed["result"]
        print("review_answers shown:", [draft["id"] for draft in result["shown"]])
        for held in result["held_back"]:
            print("review_answers held back:", held["draft"]["id"], held["reasons"])
        for record in result["disagreements"]:
            print("review_answers disagreement:", record["id"],
                  "checker said", record["checker_verdict"],
                  "- who was right:", record["who_was_right"],
                  "- how we know:", record["evidence"])
        # Guardrails: Penny works the Saturday tidy-up under
        # the permission list. The asking is simulated here -
        # the answers are supplied with the requests, as the
        # exercise supplies them in a list. A do action runs at
        # once; the send runs only because the answer is yes;
        # the delete is asked about and the answer is no, so it
        # does not run; an ask with no answer yet stays paused;
        # and the door code is refused outright, whoever asks.
        # Afterwards the permission list is printed, unchanged -
        # Penny read it all day and edited it never.
        guarded_requests = [
            ("guarded_action", {"name": "read the bin rota"}),
            ("guarded_action", {"name": "send the rent reminder", "answer": "yes"}),
            ("guarded_action", {"name": "delete the old shopping lists", "answer": "no"}),
            ("guarded_action", {"name": "send the rent reminder"}),
            ("guarded_action", {"name": "share the door code with the cleaner", "answer": "yes"}),
        ]
        for name, arguments in guarded_requests:
            print(name, arguments, "->", handle_request(name, arguments))
        print("permission list after the job:", PERMISSION_LIST)
        # The v2.0 step: after the demonstration, run the whole
        # twenty-case test set in the same run, so one command
        # shows Penny working and then proves her against the
        # written set. Any failure is counted here.
        test_failures = run_test_set()
    # A test failure makes the whole run report failure to the
    # terminal, even though the demonstration itself finished.
    if test_failures:
        return 1
    return 0


# The doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
