# AAB 2.02 — Files, APIs and the real world

**Phase 2 · Build AI Agents — The Complete Beginner Course**

Until now, everything Penny touched lived inside her own
program. This lesson steps outside. An **API** — an application
programming interface — is a published doorway into somebody
else's program: your code sends a request in the agreed shape,
and their computer sends data back. Reading a file and calling
an API look different, but they fail the same way: the thing on
the other side is not under your control.

So this lesson is really about the discipline of failure. A
file can be missing. An API can be slow, can time out, or can
say no. None of those is an emergency. Following AAB 2.01's
rule, each one comes back as **data** — an ordinary result,
marked plainly as a failure — so the agent can apologise,
explain, retry later, or carry on with the rest of its work.
What it must never do is crash and leave the household with no
answer at all. And because the result is data, the failure is
in the trace: anyone reading the run afterwards can see what
was asked, what went wrong, and what Penny did next.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, Penny survives a file that is not
there — politely, and in the trace — and an API that is too
slow or says no, with every failure returned as readable data.

## Before you start

- Watch AAB 2.02 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.01 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  API call is rehearsed with a practice stand-in, so it spends
  no model call, needs no key, and never touches the network.
  The lesson itself makes the real call.

## The steps

1. Open `files_real.py` and read the given parts first: the
   folder and file-name constants, and the practice stand-in
   that rehearses an API's answer. Do not edit the given parts.
   *Why:* the survival work only means something if the ground
   it stands on cannot move.
2. Run the starter: `python files_real.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
3. Run the check and watch it fail: `python check_aab_202.py`
   *Why:* the starter must fail — both boxes are empty, so a
   missing file and a failed API would still raise.
4. Fill the `read_notes` box: return the file's lines when it
   exists, and a polite error result naming the file when it
   does not. Never raise.
   *Why:* files go missing — renamed, moved, not yet created.
   The agent's job is to say so plainly, not to fall over.
5. Fill the `check_api` box: pass a good answer through, and
   turn a timeout and a refusal (the stand-in returning
   nothing) into plain error results. Never raise.
   *Why:* an API is somebody else's computer. Its bad day must
   not become Penny's crash.
6. Run the check again: `python check_aab_202.py` — it passes
   only when the missing file, the slow API and the refusing
   API all come back as data. Then run `python files_real.py`
   once more and read the demonstration end to end.

## The failure you will meet on purpose

Rename `household_notes.txt` for a moment and run
`python files_real.py` again. Penny should tell you, in one
plain sentence, which file she could not find — and then carry
on and fetch the household fact anyway. That carrying-on is
the whole lesson: in Phase 1, one missing piece ended the run.
Here, the run bends and continues.
