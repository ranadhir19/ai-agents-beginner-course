# AAB 1.06 — When agents go wrong

**Phase 1 · Build AI Agents — The Complete Beginner Course**

Penny works — until she does not. This lesson teaches the one
skill that fixes almost every broken agent: reading the **trace**,
in plain language the written record of what the agent actually
did, step by step — what the model asked for, what the code ran,
what came back, and what the model answered. A trace is not what
the agent was supposed to do. It is what it did.

Beginner agents fail in three families, and each family lives in
a different place:

- **Invention** — the model invents. It answers in confident words
  with no tool result behind the answer. The words sound right;
  nothing in the record supports them. (The grown-up word for
  this, named only now that the idea is working, is
  hallucination.)
- **Wrong tool** — the model picks the wrong tool. The loop and
  the words are fine; the choice was not. A clock cannot do
  arithmetic, however politely it is asked.
- **Loop** — the loop misbehaves. The model and the tools are
  fine; the repetition is not — the same step repeats, no stopping
  rule fires, and no "I am done" ever arrives.

Naming the family is not paperwork. Each family has a different
fix — better instructions and a tool the answer must rest on, a
clearer tool description, a stopping rule that actually fires —
so a wrong name sends the repair to the wrong place.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, you have read three broken traces from
the repo, named which family each failure belongs to, and written
one line of evidence from the trace itself for each call — the
diagnosis skill every later phase of this course relies on.

## Before you start

- Watch AAB 1.06 Parts 1–4 first. Every idea below was shown in
  the lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 1.05 exercise,
  and about 25 minutes. This exercise is entirely offline: it
  spends no model call and needs no key.

## The steps

1. Open `trace_diagnosis.py` in the `exercises/aab-1-06/` folder
   and read the three fixed traces first: TRACE_1, TRACE_2 and
   TRACE_3. Do not edit them.
   *Why:* a diagnosis is only worth anything if the record it
   came from cannot move — the same fixed-record rule as every
   earlier exercise.
2. Run the starter to see all three traces printed in order:
   `python trace_diagnosis.py`
   *Why:* reading the whole record before judging any of it is
   the habit this lesson teaches; a trace judged from its last
   line alone is a guess.
3. Run the check on the untouched starter and watch it fail:
   `python check_aab_106.py`
   *Why:* the starter must fail — the diagnosis boxes are empty.
   A check that passes an empty exercise would prove nothing.
4. Fill the `DIAGNOSIS` box: for each trace, one word from
   `FAMILIES` — `invention`, `wrong-tool`, or `loop` — naming
   where the failure lives.
   *Why:* the family name chooses the fix. Words, choice, or
   repetition: pick the place the record actually shows broken.
5. Fill the `EVIDENCE` box: for each trace, one sentence in your
   own words naming the exact thing in the trace that proves
   your diagnosis — for example, that no tool result appears, or
   that the same request repeats with no done signal.
   *Why:* a diagnosis without evidence is a guess. The evidence
   line is you reading the record, and it is what a second person
   would check.
6. Run the check again: `python check_aab_106.py` — it passes
   only when all three families are named correctly and every
   evidence line is a real sentence.
   *Why:* the automated check is the honest mirror: it reads the
   fixed traces, your names, and your evidence, and nothing else.

## The failure you will meet on purpose

One of the three traces is a loop that already has the right
answer in its hands — and asks for it again anyway. Sit with that
one. An agent does not need to be wrong to be broken; it only
needs to never stop. That is why AAB 1.05's stopping rules exist,
and why this lesson reads traces before Phase 2 builds anything
bigger on top of them.
