# AAB 2.05 — Planning

**Phase 2 · Build AI Agents — The Complete Beginner Course**

An agent that starts doing a job before it has seen the whole
job discovers its problems halfway through, when they are
expensive. An agent that plans first — breaks the job into
small steps, in order, and checks every step while the plan is
still only paper — discovers the same problems for free.

This lesson builds that planning by hand. There are two honest
ways to run a job: plan-then-act, where the steps are written
and checked before anything is done, and act-and-adjust, where
each step is chosen as you go. Act-and-adjust suits a job you
cannot see the end of. A job you *can* see whole — like a
weekly shop with a list, a budget and a house to store it in —
deserves a plan: a checklist the agent can tick off, one true
tick at a time. And when a step fails anyway, the answer is
not to improvise in the shop: it is to re-plan, on paper, and
put the new plan through the same check as the old one.

The habit that matters most is the order: the check comes
before the action, always. A step that cannot be done must
surface in the plan, while nothing has been bought, carried
or promised yet.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, the weekly shop is broken into six
ordered steps, the plan check surfaces the one step that
cannot be done — by name and number — before any step is
ticked off, a plan whose steps can all be done passes the
check, the step where the money runs out is flagged, steps
tick off one at a time, and the failed step is re-planned on
paper into a plan that passes the same check.

## Before you start

- Watch AAB 2.05 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.04 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  shop notes are a local text file and the planning is plain
  list work, so it spends no model call, needs no key, and
  never touches the network.

## The steps

1. Open `shop_notes.txt` and read it first: a title line, then
   one line per item — its name, its cost, and the one thing
   it needs. Do not edit it.
   *Why:* the notes, the budget and the house's storage are the
   ground the plan stands on — if the ground moves, the check
   means nothing.
2. Open `planning.py` and read the given parts: the weekly
   budget, the storage the house actually has, and the given
   `parse_shop_notes` box. Do not edit the given parts.
   *Why:* what is possible and what may be spent are decisions
   a person made, written where you can read them — the plan
   works inside them, never around them.
3. Run the starter: `python planning.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
4. Run the check and watch it fail: `python check_aab_205.py`
   *Why:* the starter must fail — all four boxes are empty, so
   no breaking-down, checking, ticking or re-planning exists
   yet.
5. Fill the `build_plan` box: one numbered step per item, in
   the notes' order, each carrying its item, cost and need,
   and starting not done.
   *Why:* a written list of small steps, in order, is what
   plan-then-act means in practice — the steps exist before
   any of them is done.
6. Fill the `check_plan` box: walk the steps in order, keep a
   running total of the cost, and collect a plain problem
   sentence for every step whose need the house does not have,
   and for the step where the running total passes the budget.
   *Why:* this check is the exercise's heart. Surfacing an
   impossible step on paper costs nothing; meeting it halfway
   through the job can cost the whole job.
7. Fill the `tick_off` box: mark exactly the named step done;
   a number with no step is a plain refusal, not a crash.
   *Why:* a checklist only helps if its ticks are true — one
   step, ticked when it is finished and not before.
8. Fill the `replan` box: return a new plan with the failed
   step gone, the replacement (when one is given) last, the
   steps renumbered from 1, and the ticks already earned kept.
   The plan you were handed is not changed.
   *Why:* a failed step is information, not the end of the job
   — and the new plan earns its ticks only after it passes
   the same check as the old one.
9. Run the check again: `python check_aab_205.py` — it passes
   only when the breaking-down, the before-any-action check,
   the ticking and the re-planning all behave. Then run
   `python planning.py` once more and read what it prints: a
   plan, its problem named before anything is done, a
   re-planned shop that checks out, and every step ticked —
   with your own eyes.

## The step you will break on purpose

The notes already hold one step that cannot be done: an item
that needs storage this house does not have. Watch where it
surfaces — in the plan check, on paper, before a single step
is ticked. Then invent one of your own: add an item to your
own copy of the notes that breaks the budget instead, and
watch the check name the step where the money runs out. Then
write one line, for yourself, on a job from your own week
where checking the whole plan first would have been cheaper
than discovering the problem halfway through.
