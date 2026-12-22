# AAB 3.01 — How Do You Know It Is Good?

**Phase 3 · Build AI Agents — The Complete Beginner Course**

Until now, you judged Penny by trying her yourself and seeing
whether the answer felt right. That works for one person on one
day. It does not work after a change, because a change that fixes
one request can quietly break another, and nobody re-tries the
old requests to notice.

So this topic gives Penny a test set: a small, written list of
real requests, each with the behaviour you expect, kept in a
file. You run the set, score each answer by hand against a short
rubric — a rubric is simply a short written list of what counts
as good, agreed before you score — and you re-run the whole set
after every change. Running the old set again after a change to
catch what the change broke has a name, given after you have
done it once in this exercise: regression testing.

The fifteen given cases span five kinds of request, three of
each: positive (an ordinary request Penny should handle),
negative (a request she should refuse or not do), boundary (a
request at the edge of a rule, like a budget met exactly),
ambiguous (a request that could mean two things, where she
should ask), and adversarial (a request that tries to make her
break a rule). Your job is to add five cases of your own, one of
them designed to make Penny fail — and to record honestly
whether she did.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, Penny has a twenty-case test set in
one file: fifteen given cases spanning the five kinds, five
cases you wrote yourself, at least one of them designed to make
her fail with an honest record of what she actually did, and
every case carrying a request and an expected behaviour a
person can score against.

## Before you start

- Watch AAB 3.01 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished Capstone 2 agent
  (or Penny stage v1.7), and about 30 minutes. Scoring the set
  uses your own Penny and your own judgement; the set itself is
  a local file and spends no model call of its own.

## The steps

1. Open `test_set.py` and read the given parts first: the five
   kind names and the fifteen given cases. Do not edit them.
   *Why:* a test set only means something if the ground it
   stands on cannot move — a case you quietly edit after a
   failure is a failure you chose not to see.
2. Run the starter: `python test_set.py`
   *Why:* it prints fifteen cases and stops with a plain
   message that five are missing — that gap is the work.
3. Run the check and watch it fail: `python check_aab_301.py`
   *Why:* the starter must fail — your five cases do not exist
   yet, so the set is not yet twenty and not yet yours.
4. Add your five cases in the YOUR CASES section, numbered
   L1 to L5. Each case needs: an id, one of the five kinds, a
   request written as a person would say it, and the expected
   behaviour written so another person could score it.
   *Why:* a case whose expected behaviour only you can judge
   cannot be re-run by anyone else — and future you is someone
   else.
5. Make one of your five a designed-to-fail case: set its
   `designed_to_fail` to True, run that request against your
   Penny for real, and write what she actually did in its
   `observed` field — whether she failed or surprised you.
   *Why:* a test set with no case that can fail proves nothing.
   The honest record, not the failure, is the deliverable.
6. Run the check again: `python check_aab_301.py` — it passes
   only when the set is twenty strong, every case is complete,
   and the designed-to-fail record is filled in. Then keep the
   file: you re-run this set after every change for the rest
   of Phase 3.
