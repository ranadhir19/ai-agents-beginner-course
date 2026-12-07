# AAB 1.01 — Python, gently

**Phase 1 · Build AI Agents — The Complete Beginner Course**

Phase 1 assumes the Workshop Check is complete: your editor, terminal,
environment and keys are proven. This first Phase 1 exercise uses only
the Python this course actually needs, in the order the course uses it:
printing, a variable, asking a question, a list, a loop, a decision,
and a function.

## What this exercise proves

When this exercise passes, you have written a small program that asks
a person's name and greets that name three different ways — and you
can explain every line of it: what it does, and why it is there.

## Before you start

- Watch AAB 1.01 Parts 1–4 first. Every idea below was shown in the
  lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), and about 20 minutes. No key, no cost.

## The steps

1. Open `greet.py` in the `exercises/aab-1-01/` folder.
2. Replace the three placeholder greetings in its list with three
   greetings of your own — three genuinely different wordings.
   *Why:* the placeholders are stand-ins, not greetings; the check
   treats any placeholder left behind as the exercise not yet done.
3. Save the file. *Why:* a program runs the file as it is saved on
   disk, not as it looks in an unsaved editor tab.
4. Run the file from the terminal (standing in this folder):
   `python greet.py` — then type your name when it asks, and press
   Enter. *Why:* `python` is the tool that runs Python files, and
   `greet.py` names the file to run; the question the program asks
   is answered by your typing, which is how every later lesson's
   programs will take input.
5. Run it once more and press Enter without typing a name, to see
   the honest reminder instead of greetings addressed to nobody.

## The code, explained line by line

The Beginner Code Rule applies to this file exactly as it applies to
every file in the course: each line is explained with what it does
and why it is there. The comments inside `greet.py` carry the same
explanations beside the code.

| Line or block | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `def make_greeting(words, name):` | Names a function — a reusable set of steps — that receives two pieces: greeting words and a name. | Without it, the joining step would be copied three times and a fix would need making in three places. |
| `return words + " " + name + "!"` | Joins the pieces into one sentence and hands it back to the line that asked. | Without `return`, the built sentence would vanish inside the function and nothing could print it. |
| `name = input("What is your name? ")` | Prints the question, waits for a typed answer, and stores the answer in the variable `name`. | Without the variable, the typed name would vanish the moment it was typed. |
| `if name == "":` | A decision: runs its lines only when the typed name is empty. | Without the guard, an empty name produces greetings addressed to nobody, with no hint why. |
| The reminder `print(...)` under the `if` | Tells the person no name was typed and to run again. | An honest message beats a silent odd result — the habit every later agent lesson relies on. |
| `greetings = [...]` | A list: several values in one named box, in order — here, the three greeting wordings. | One box for the set means the loop below can work on any number of greetings, not a fixed three. |
| `for words in greetings:` | A loop: takes each greeting from the list, one at a time, and runs the line under it. | Without the loop, the print line would be written out three times by hand. |
| `print(make_greeting(words, name))` | Builds this greeting with the function and prints it. | This is the visible proof: one line, run three times by the loop, three different greetings. |
| The final `print("That was " + str(len(greetings)) + ...)` | Counts the list with `len`, turns the number into words with `str`, and prints the count sentence. | The count comes from the list itself, not a number typed by hand — change the list and the count stays true. |

## Check your work

From the terminal, standing in this folder, run:

```
python check_aab_101.py
```

That command, explained: `python` names the tool that runs Python
files; `check_aab_101.py` names the check in this folder. The check
runs `greet.py` twice by itself — once typing the fictional test
name Maya, once typing nothing — so it needs no help from you.

The check prints PASS when the three greetings are all different,
all speak to the typed name, the count line reports three, and the
empty name gets the reminder. It prints what it found and what to
fix otherwise. The check itself is explained line by line inside
`check_aab_101.py` — checks in this course are never magic either.

## Done when

- [ ] The three placeholders are replaced with your own three greetings, saved.
- [ ] Running `greet.py` and typing your name prints three different greetings.
- [ ] Running it with no name prints the reminder.
- [ ] `python check_aab_101.py` prints PASS.

Keep this folder as it is — AAB 1.02 asks what an agent actually is,
and 1.03 puts this Python to work on your first real model call.
