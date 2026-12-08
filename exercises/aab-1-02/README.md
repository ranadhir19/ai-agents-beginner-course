# AAB 1.02 — What an agent actually is

**Phase 1 · Build AI Agents — The Complete Beginner Course**

An agent, in plain language, is four parts working together: a
**model** (the part that reads words and writes words), **instructions**
(the standing orders the model works under), **tools** (things the
model may ask the program to do in the world), and a **loop** (the
program asks the model, acts on what comes back, and asks again until
the job is done). Not everything with a model in it is an agent, and
not everything useful is one either. This exercise teaches the
three-way sort that keeps them straight:

- A **chatbot** answers in words, and does nothing else.
- A **script** follows fixed orders, in the same steps every time.
- An **agent** decides its next step as it goes, using tools and
  looking at what came back.

## What this exercise proves

When this exercise passes, you have sorted eight everyday programs
into chatbot, script, and agent — and defended every call in one line
of your own words, naming the fact that decided you.

## Before you start

- Watch AAB 1.02 Parts 1–4 first. Every idea below was shown in the
  lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), and about 20 minutes. No key, no cost.
  This exercise runs no model — the sorting is yours, not a model's.

## The steps

1. Open `sort.py` in the `exercises/aab-1-02/` folder.
2. In the `ANSWERS` box, replace each placeholder with exactly one
   label: `chatbot`, `script`, or `agent`.
   *Why:* the placeholder is a stand-in, not an answer; the check
   treats any placeholder left behind as the exercise not yet done.
3. In the `REASONS` box, replace each placeholder with one line in
   your own words defending that label — name the fact in the
   program's description that decided you.
   *Why:* a label with no defence is a guess, and the defence is
   where the learning in this exercise lives.
4. Save the file. *Why:* a program — and the check — reads the file
   as it is saved on disk, not as it looks in an unsaved editor tab.
5. Run the file from the terminal (standing in this folder):
   `python sort.py` — and read your own sorting back as a table.
   *Why:* `python` is the tool that runs Python files, and `sort.py`
   names the file to run; seeing your eight calls together is how
   you spot the one that does not sit right before the check does.

## The three questions

Ask them in this order for any program, in this course and beyond:

1. Does it only answer in words, and do nothing else? Then it is a
   **chatbot** — even if the model inside it is very clever.
2. Does it follow the same fixed steps every time, with nothing
   deciding a next step? Then it is a **script** — even if it is
   long, useful, and runs all night.
3. Does it decide its next step as it goes — choosing tools, reading
   results, and choosing again? Then it is an **agent**.

## The code, explained line by line

The Beginner Code Rule applies to these files exactly as it applies
to every file in the course: each line is explained with what it
does and why it is there. The comments inside `sort.py` and
`check_aab_102.py` carry the same explanations beside the code.

| Line or block | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `PROGRAMS = [...]` | The eight given programs: a number and a plain description each. | The descriptions carry the deciding facts; without them there is nothing to sort from. |
| `ANSWERS = {...}` | Your sorting box: one label per program number. | One named place for all eight calls means the check judges the same answers you see. |
| `REASONS = {...}` | Your defence box: one line of your own words per program. | The defence is the learning; without it a right label could be a lucky guess. |
| The `if __name__ == "__main__":` doorway | Runs the printing only when the file is run directly. | Without it, the check could not read the boxes without the table printing over its work. |
| `for number, description in PROGRAMS:` | A loop taking each program in order, one at a time. | Without the loop, the print line would be written out eight times by hand. |
| The `print(...)` inside the loop | Prints one line: the number, your label, and your reason. | This is the visible proof — your whole sorting, readable at a glance. |

## Check your work

From the terminal, standing in this folder, run:

```
python check_aab_102.py
```

That command, explained: `python` names the tool that runs Python
files; `check_aab_102.py` names the check in this folder. The check
reads the `ANSWERS` and `REASONS` boxes in your saved `sort.py`, so
it needs no help from you.

The check prints PASS when all eight labels match the three-question
sort and every reason is a real line of your own words. It prints
what it found and what to fix otherwise — including which programs
are sorted differently, without telling you their labels: re-reading
those descriptions and re-asking the three questions is the fix.
The check itself is explained line by line inside
`check_aab_102.py` — checks in this course are never magic either.

## Done when

- [ ] All eight placeholders in `ANSWERS` are replaced with labels, saved.
- [ ] All eight placeholders in `REASONS` are replaced with your own defences, saved.
- [ ] Running `sort.py` prints your sorting as an eight-line table.
- [ ] `python check_aab_102.py` prints PASS.

Keep this folder as it is — AAB 1.03 makes your first real model
call, and this sort is how you will know what that call is — and is
not — on its own.
