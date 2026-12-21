# AAB 2.06 — More Than One Agent

**Phase 2 · Build AI Agents — The Complete Beginner Course**

One agent working alone shows you whatever it produced,
mistakes included. The smallest useful team is two: a doer,
who does the work, and a checker, who reviews that work
against a short list before anyone else sees it. The doer
drafts an answer; the checker asks only the questions on its
list — does this answer name where it came from, is it short
enough to read at a glance, does it carry anything that must
never be shown — and only the answers that pass the list are
shown. The rest are held back, with the reason attached.

A short list is the checker's strength and its limit. It is
quick, it is visible, and anyone can read it and argue with
it. But it tests the shape of an answer, never its truth — so
a checker can hold back a right answer for breaking a rule of
thumb, and can wave through a wrong answer that happens to be
short and well sourced. That is why the honest rule comes
first: one agent is enough, most of the time. A second agent
earns its place only when the work is important enough, or
mistake-prone enough, that a review is worth its cost — and
even then the checker is a helper to be checked, never a
judge whose word is final.

So this lesson builds the team and then does the important
thing: it catches the checker being wrong, in writing. When
the doer and the checker disagree, the record says who was
right and how we know — and "how we know" is never an agent's
opinion. It is the household handbook from AAB 2.04, the
ground both agents stand on.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, the checker reviews all five of
Penny's draft answers against the short list and gives each
one a verdict with its reasons, the gate shows only the
answers that pass and holds the rest back with their reasons,
one correct answer is wrongly flagged by the checker for
being too long, and the disagreement record proves the
checker wrong from the handbook — naming the doer as right,
and the handbook sentence that settles it.

## Before you start

- Watch AAB 2.06 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.05 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  draft answers are a local text file and the checking is plain
  word counting, so it spends no model call, needs no key, and
  never touches the network.

## The steps

1. Open `draft_answers.txt` and read it first: a title line,
   then one line per draft — the question, the doer's draft
   answer, the source it names, whether the handbook says it
   is right or wrong, and the handbook sentence that settles
   it. Do not edit it.
   *Why:* the handbook verdicts are the ground this exercise
   stands on — the checker never looks at them, but the
   disagreement record does, and if the ground moves, the
   record means nothing.
2. Open `teamwork.py` and read the given parts: the checker's
   short list, the word limit, the secret words, and the given
   `parse_draft_answers` box. Do not edit the given parts.
   *Why:* the list is a set of decisions a person made, written
   where you can read them — the checker works inside that
   list, never around it, and never beyond it.
3. Run the starter: `python teamwork.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
4. Run the check and watch it fail: `python check_aab_206.py`
   *Why:* the starter must fail — all three boxes are empty, so
   no reviewing, gating or recording exists yet.
5. Fill the `review_drafts` box: check each draft against the
   short list only — a named source, no more than the word
   limit, no secret word — and return one verdict per draft,
   with a plain reason for every rule broken. Never look at a
   draft's truth or evidence fields.
   *Why:* a checker that peeks at the answer key is not
   checking; it is copying. The real checker only has its
   list, and the exercise only teaches anything because the
   list, honestly applied, can still be wrong.
6. Fill the `show_gate` box: the drafts the checker passed are
   shown; the drafts it failed are held back, each with its
   reasons attached.
   *Why:* a review nobody acts on is decoration. The gate is
   what makes the checker matter — and the reasons are what
   let the household overrule the gate when it is wrong.
7. Fill the `disagreement_record` box: wherever the checker's
   verdict and the handbook truth disagree, write the record —
   who was right, and the handbook sentence that proves it.
   Where they agree, write nothing.
   *Why:* a team that never writes down its disagreements
   learns nothing from them. This record is the difference
   between trusting a checker and knowing how far to trust it.
8. Run the check again: `python check_aab_206.py` — it passes
   only when the reviewing, the gating and the recording all
   behave, including the record that proves the checker wrong.
   Then run `python teamwork.py` once more and read what it
   prints: the answers shown, the answers held back with their
   reasons, and the disagreements written down, with your own
   eyes.

## The disagreement you will catch on purpose

The drafts already hold the exercise's core moment: one
answer the checker flags — for being too long — that the
handbook proves completely right. The doer was right, the
checker was wrong, and the only thing that settles it is the
handbook sentence, not either agent's confidence. There is a
second disagreement hiding in the same drafts, in the other
direction: a short, well-sourced answer the checker passes
that the handbook proves wrong. Find both in the record. Then
write one line, for yourself, on a job from your own week
where one agent — or one person — working alone was enough,
and one where a checker would have earned its place.
