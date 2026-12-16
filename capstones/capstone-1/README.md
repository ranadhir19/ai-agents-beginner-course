# Capstone 1 — Penny, the household helper: learner pack

**Phase 1 · Build AI Agents — The Complete Beginner Course**

This folder is everything you need to attempt Capstone 1 after
finishing Phase 1 (AAB 1.01–1.06). The brief itself lives one
folder up, in `capstones/01-penny-household-helper.md` — read it
first. This pack gives you the inputs the brief promises:

- `requests.md` — the twelve household requests, in the order to
  run them, with the three tools Penny may use named beside each
  request that needs one.
- `capstone_results.py` — the results file you fill in as you run
  each request against your own Penny. It starts empty on purpose.
- `check_capstone_1.py` — the automated check. It reads your
  results file and tests the parts a machine can test: all twelve
  outcomes recorded, the impossible request refused with its
  reason named, and the what-broke-first paragraph written.

## The order to work in

1. Build your Penny from your Phase 1 exercise code: instructions
   with house rules, at least three tools, a loop with stopping
   rules, and a trace you can read aloud.
2. Run the twelve requests in order. After each one, record the
   outcome in `capstone_results.py` in your own words, from the
   trace — not from what you hoped Penny would do.
3. Write the what-broke-first paragraph last, when the run is
   finished and the record is complete.
4. Run `python check_capstone_1.py`. It must pass before you call
   the capstone done. A documented, honest partial success beats
   a polished claim — if a request failed, record the failure.

All scenarios are fictional. Penny's household is invented for
this course. The check is entirely offline: it spends no model
call and needs no key.
