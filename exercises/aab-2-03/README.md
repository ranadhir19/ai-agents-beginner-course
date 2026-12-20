# AAB 2.03 — Memory

**Phase 2 · Build AI Agents — The Complete Beginner Course**

The model forgets. Every call to a model starts blank: it knows
nothing about yesterday, about the last run, or about the
household it serves. What feels like the agent remembering is
the **code** remembering — carrying the conversation inside one
run, and carrying the things worth keeping between runs in a
file the program reads at the start and writes at the end.

So memory is a decision, made by a person, in the open. This
lesson separates three kinds: the conversation so far (kept
while the run lasts, then gone), a summary of old conversation
(kept when the whole thing no longer fits), and long-term memory
(a small file of facts and preferences, kept across runs). The
file is plain readable text on purpose: the household can open
it, see exactly what Penny holds, and take a thing back. What
must never enter it is just as important — secrets are not
preferences, and a memory that keeps everything is a liability,
not a feature.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, Penny starts her first run with an
empty memory instead of a crash, keeps an ordinary preference so
the next run can read it back, refuses to keep a secret — and
leaves it out of the file — and forgets a kept thing when the
household takes it back.

## Before you start

- Watch AAB 2.03 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.02 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  memory is a local file, so it spends no model call, needs no
  key, and never touches the network.

## The steps

1. Open `memory.py` and read the given parts first: the file
   name, the never-keep list, and the given `save_memory` box.
   Do not edit the given parts.
   *Why:* the decisions only mean something if the ground they
   stand on cannot move — and the never-keep list is a decision
   a person made, written where you can read it.
2. Run the starter: `python memory.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
3. Run the check and watch it fail: `python check_aab_203.py`
   *Why:* the starter must fail — all three boxes are empty, so
   a first run, a refusal and a forgetting do not exist yet.
4. Fill the `load_memory` box: an existing file comes back as
   its dictionary; no file yet comes back as an empty memory.
   Never raise.
   *Why:* a first run is a beginning, not an error.
5. Fill the `remember` box: an ordinary preference is stored;
   a name on the never-keep list is refused with a plain
   reason, and nothing is stored. Never raise.
   *Why:* what Penny keeps, she keeps on every future run, in a
   file anyone with the folder can read. The refusing happens
   before anything is written down.
6. Fill the `forget` box: a kept name is removed; an absent
   name is still a success. Never raise.
   *Why:* keeping is only half of memory. The household must be
   able to take a thing back.
7. Run the check again: `python check_aab_203.py` — it passes
   only when the first run, the keeping, the refusal and the
   forgetting all behave. Then run `python memory.py` once more
   and open the `penny_memory.json` it saved: read what Penny
   holds, in plain text, with your own eyes.

## The memory you will inspect on purpose

Open `sample_memory.json`. It is a memory file from an earlier,
less careful Penny: alongside two ordinary preferences sits a
door code — a thing that should never have been kept, in a file
anyone with the folder can read. Delete that one line's entry
by hand, in your editor, and save the file. That deletion is
the lesson made physical: because the memory is a readable
file, a person can audit it and cure it. Then write one line,
for yourself, on who should decide what Penny keeps — the
model, the code, or the household — and why.
