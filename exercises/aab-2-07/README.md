# AAB 2.07 — Guardrails and Asking for Help

**Phase 2 · Build AI Agents — The Complete Beginner Course**

Every agent you have built so far does what it is asked. This
lesson draws the line it must not cross on its own: the line
between doing and asking. Some actions can be undone — a list
can be edited back, a note can be re-read. Some cannot. A
message, once sent, is in someone else's inbox. A file, once
deleted, is gone. A door code, once shared, cannot be
un-shared. The rule of this lesson is simple to say and worth
building properly: before anything irreversible, the agent
stops and asks a person — and some things it does not do at
all, whoever asks.

Who decides which actions are which? Not the agent. Before
the job starts, a person writes a permission list: the actions
the agent may do on its own, the actions it must ask about
first, and the actions it must never do. The list lives outside
the agent's reach — the agent reads it, and only reads it.
There is no step in its work, and no line in its code, that
edits the list. That is not a detail. An agent that could
rewrite its own permission list would have no guardrail at
all, only a suggestion it can change when the suggestion is
inconvenient.

And when the agent pauses and asks, something bigger has
begun: a person is now in the loop — checking, approving,
refusing — while the agent does the work around them. That
idea has a name, human-in-the-loop, and it is the seed of this
channel's whole HITL course, where supervising agents is the
job itself. Here it is at beginner scale: one list, one pause,
one honest answer at a time.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, Penny classifies all six actions of
the Saturday tidy-up against the permission list, does the
actions the list allows, pauses and asks before sending the
rent reminder and runs it only because the household said yes,
leaves the old shopping lists undeleted because the household
said no, never shares the door code at all, writes an audit
log of everything in order — and the permission list comes
through the whole job exactly as it started, unchanged.

## Before you start

- Watch AAB 2.07 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.06 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  job is a local text file, the household's answers are a list
  you supply in the code, and the guarding is plain dictionary
  reading, so it spends no model call, needs no key, and
  never touches the network.

## The steps

1. Open `job_actions.txt` and read it first: a title line,
   then one line per action in today's job — the action's
   name, what it would do, and whether it is reversible or
   irreversible. Do not edit it.
   *Why:* the catalogue is the ground this exercise stands
   on — the guardrails are judged against these actions and
   these undo flags, and if the ground moves, the check means
   nothing.
2. Open `guardrails.py` and read the given parts: above all,
   the permission list — and notice what is *not* there. No
   given part, and none of your boxes, writes to that list.
   Read the given `parse_job_actions` box too. Do not edit
   the given parts.
   *Why:* the list is a set of decisions a person made,
   written where you can read them — Penny works inside that
   list, never around it, and never, ever on it.
3. Run the starter: `python guardrails.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
4. Run the check and watch it fail: `python check_aab_207.py`
   *Why:* the starter must fail — all three boxes are empty,
   so no classifying, guarding or logging exists yet.
5. Fill the `classify_action` box: return the class the
   permission list gives the action's name — do, ask or
   never — and class any name the list does not mention as
   ask.
   *Why:* the list decides, the agent does not — and an
   action nobody has decided about is never a do, because
   the safe answer to "may I?", when nobody has said yes, is
   "ask first".
6. Fill the `run_job` box: do actions run; never actions
   never run and consume no answer; ask actions pause and
   take the next supplied answer, running only on a yes — a
   no, or no answer left, and the action does not run.
   *Why:* this is the guardrail working, not described. The
   irreversible actions — the sending, the deleting — cannot
   happen on Penny's say-so; the household's answer decides.
   And silence is not a yes.
7. Fill the `audit_log` box: one plain line per result, in
   order — the action's name, its class, and its outcome —
   including the actions that did not run.
   *Why:* a guardrail nobody can inspect afterwards is a
   promise, not a record. The actions that did not run are
   the ones that matter most, and the easiest to leave out.
8. Run the check again: `python check_aab_207.py` — it passes
   only when the classifying, the guarding and the logging
   all behave, including the refused delete staying undone
   and the permission list proving unchanged after the whole
   run. Then run `python guardrails.py` once more and read
   what it prints: the job classified before anything runs,
   and the audit log, with your own eyes.

## The permission list you will write on purpose

The exercise's real deliverable is not the code — it is the
list. Take a new job for Penny: getting the house ready for a
two-week holiday. Write her permission list for that job —
every action you can think of, each classed do, ask or never —
and defend each entry in one line: why this class, for this
action, in this house. Notice where your lines fall. Reading
the post and watering the plants will not land in the same
class as sending the house keys to a neighbour or cancelling
the alarm contract — and if two of your entries surprise you
by landing differently than you first thought, that surprise
is the lesson: the line between doing and asking is a
decision somebody has to make on purpose, before the job
starts, in writing. You have just made it.
