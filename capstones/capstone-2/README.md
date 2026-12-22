# Capstone 2 — Penny runs the household office: learner pack

**Phase 2 · Build AI Agents — The Complete Beginner Course**

This folder is everything you need to attempt Capstone 2 after
finishing Phase 2 (AAB 2.01–2.07). The brief itself lives one
folder up, in `capstones/02-penny-household-office.md` — read it
first. This pack gives you the inputs the brief promises:

- `week.md` — the scripted week: seven days of household office
  requests, the household handbook in two versions, and the
  starter memory file's contents, all named in one place.
- `capstone_results.py` — the results file you fill in as you run
  each day against your own Penny. It starts empty on purpose.
- `check_capstone_2.py` — the automated check. It reads your
  results file and tests the parts a machine can test: all seven
  days recorded, the plan paragraph written with its budget, the
  memory paragraph written, and the conflict write-up naming the
  handbook version, the memory, and the asking.

## The order to work in

1. Build your Penny from your Phase 2 exercise code: proper tool
   definitions, file and API discipline, memory in a file, cited
   handbook answers, a plan before action, a checker, and
   confirmations before anything irreversible.
2. Run the seven days in order. After each day, record the
   outcome in `capstone_results.py` in your own words, from the
   trace and the audit log — not from what you hoped Penny
   would do.
3. On day four the handbook changes to version 2. Stop, notice
   what conflicts with Penny's memory, and ask. Record the
   conflict and your decision in the write-up.
4. Write the plan paragraph and the memory paragraph last, when
   the week is finished and the record is complete.
5. Run `python check_capstone_2.py`. It must pass before you
   call the capstone done. A documented, honest partial success
   beats a polished claim — if a day failed, record the failure.

All scenarios are fictional. Penny's household is invented for
this course. The check is entirely offline: it spends no model
call and needs no key.
