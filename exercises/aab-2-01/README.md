# AAB 2.01 — Tools done properly

**Phase 2 · Build AI Agents — The Complete Beginner Course**

In Phase 1 Penny's tools worked, but they were held together by
habit: the code knew which tool existed, the model was told in
passing, and a bad request crashed the run. This lesson gives a
tool the standard shape every provider supports.

A **tool definition** is a small written card that tells the
model, in a fixed layout, three things: the tool's name, a
description written for the model (not for a human reader — the
model chooses from these words, so the words must say when to
use the tool and when not to), and its arguments — the named
pieces of information the tool needs, with the kind of each
piece and which ones are required.

The second half of the lesson is just as important: when a tool
request is wrong, the tool does not crash. It returns the error
as **data** — an ordinary result the model can read and react
to, in the same shape as a success, marked plainly as a failure.
A crash ends the conversation. An error returned as data lets
the agent recover, explain, or ask again.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, you have converted a hand-built tool
into a proper definition and shown one error handled gracefully:
a wrong request comes back as readable data, not a crash.

## Before you start

- Watch AAB 2.01 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 1.05 exercise,
  and about 25 minutes. This exercise is entirely offline: it
  spends no model call and needs no key.

## The steps

1. Open `tools_proper.py` and read the given hand-built adding
   code first. Do not edit the given part.
   *Why:* the conversion only means something if the starting
   point cannot move.
2. Run the starter: `python tools_proper.py`
   *Why:* see the plain adding result before any definition
   exists — the behaviour stays the same, only the shape grows up.
3. Run the check and watch it fail: `python check_aab_201.py`
   *Why:* the starter must fail — the definition box is empty
   and wrong requests still raise instead of returning data.
4. Fill the `TOOL_DEFINITION` box: the name `add`, a description
   written for the model that says when to use it, and the two
   required number arguments `a` and `b`.
   *Why:* the model can only choose a tool it can read about.
   A vague description is a wrong-tool failure waiting to happen
   (AAB 1.06 named that family).
5. Fill the `handle_request` box so a good request returns a
   success result and a wrong one — an unknown tool name, or a
   missing argument — returns an error result as data, without
   raising.
   *Why:* the loop must survive a bad request. Returning the
   error as data is what lets the model react instead of the
   program dying.
6. Run the check again: `python check_aab_201.py` — it passes
   only when the definition is complete and every wrong request
   comes back as data.

## The failure you will meet on purpose

Ask for a tool that does not exist. In Phase 1 that ended the
run. Here it must come back as an ordinary, readable result
that says plainly what went wrong. Sit with the difference:
the agent did not get smarter — its failures got survivable.
