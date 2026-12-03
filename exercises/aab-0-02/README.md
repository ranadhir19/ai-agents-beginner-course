# AAB 0.02 — The terminal and Python

**Workshop Check, part 2 of 4.** Phase 0 · Build AI Agents — The Complete Beginner Course

## What this exercise proves

When this exercise passes, you can do the thing every later lesson assumes:
open a terminal, move to the right folder, and run a Python file from a
written command — and prove your Python installation works. Part 1 ran a
file with a button; this part runs it with your own words, because agents
are started, stopped and inspected from the terminal all course long.

## Before you start

- Workshop Check part 1 complete (AAB 0.01): VS Code opens your course
  folder and `hello_name.py` passes its check.
- Python installed, as shown in AAB 0.02 Parts 1–4. No account, no cost.

## The five commands this course relies on

A terminal is a way to give the computer written orders and read its
written answers. The course uses five commands and no more; each is
explained here with what it does and why it is there — commands count as
code under the Beginner Code Rule.

| Command | What it does, in plain language | Why the course relies on it |
|---|---|---|
| `cd folder-name` | Moves the terminal into the named folder. `cd` is short for "change directory" — directory is the terminal's word for a folder. | A command only sees the folder the terminal is standing in. Running a file from the wrong folder is the single most common beginner error in this course; `cd` is the fix. |
| `pwd` (Mac/Linux) or `Get-Location` (Windows PowerShell) | Prints the folder the terminal is standing in right now. | Your way of checking before you run: if this answer is not the folder your file lives in, nothing after it can work. |
| `ls` (Mac/Linux) or `dir` (Windows) | Lists the files in the folder the terminal is standing in. | Proves the file you are about to run is actually here, spelled the way you think it is. |
| `python --version` | Asks the Python tool to state its version and stop. Nothing is run. | The installation proof. If this prints a version, Python is installed and the terminal can find it. If it prints an error, Python is missing or not on the path the terminal searches — the lesson's Part 2 covers both fixes. On some machines the tool's name is `python3`; both names mean the same tool. |
| `python hello.py` | Runs the file named `hello.py` with Python and shows whatever it prints. | The shape of every run in the course: the tool's name, then the file you want it to carry out. |

## The steps

1. Open VS Code with your course folder open, then open the integrated
   terminal (Terminal, then New Terminal). It starts standing in your
   course folder.
2. Run `python --version` (or `python3 --version`). Write the version it
   prints into your notes — the check below asks for a working version,
   and Part 3 of the lesson explains what the numbers mean.
3. Move into this exercise's folder: `cd exercises/aab-0-02` (from the
   course folder). Check where you are with `pwd` or `Get-Location`, and
   list the files with `ls` or `dir` — you should see `hello.py`.
4. Run the course's hello script from the terminal: `python hello.py`.
   It should print two lines: a greeting and the Python version it ran
   under, in the script's own words.
5. Run the check: `python check_aab_002.py`.

## `hello.py`, explained line by line

| Line | What it does | Why it is there |
|---|---|---|
| `import sys` | Brings in Python's own `sys` tool, which can report facts about the Python running the file. | The script's second line needs the version from somewhere honest — the Python that is actually running, not a number typed in by hand that could be wrong. |
| `print("Hello from your workshop")` | Prints the greeting words. | The visible win: if words appear, the terminal found the file and Python carried it out. |
| `print("Python version:", sys.version.split()[0])` | Prints the words "Python version:" followed by just the version number. `sys.version` is a long sentence about this Python; `.split()[0]` keeps only its first word, which is the version number. | Connects the two proofs: the file ran, and it ran under a real, named Python — the same fact `python --version` states from outside the file. |

## Check your work

```
python check_aab_002.py
```

The check re-runs `hello.py` itself, confirms both printed lines, and
confirms the version inside the output matches the Python running the
check. Every line of the check is explained in its own comments.

## Done when

- [ ] `python --version` prints a version in your terminal.
- [ ] You reached `exercises/aab-0-02` with `cd` and proved it with `pwd` / `Get-Location` and `ls` / `dir`.
- [ ] `python hello.py` prints both lines.
- [ ] `python check_aab_002.py` prints PASS.

## The project folder shape (from the lesson, for your notes)

The course folder keeps code in topic folders under `exercises/`, the
growing agent under `thread-project/`, and your own notes wherever you
like outside those. The shape matters later for one practical reason:
every check in this course finds its files by standing next to them, so a
file moved out of its folder is a file its check can no longer find.
