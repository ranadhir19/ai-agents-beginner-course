# AAB 0.01 — Meet your workshop: VS Code from zero

**Workshop Check, part 1 of 4.** Phase 0 · Build AI Agents — The Complete Beginner Course

## What this exercise proves

When this exercise passes, you have proven four things on your own machine:
VS Code is installed, you can open a folder as a project, you can create,
edit and save a file, and you can run that file and see its output. Nothing
about agents yet — a workshop that works comes first, on purpose.

## Before you start

- Watch AAB 0.01 Parts 1–4 first. Every step below was shown in the lesson,
  in the same order.
- You need: a computer with VS Code installed (Part 1 of the lesson), and
  about 20 minutes. No account, no key, no cost.

## The steps

1. Open VS Code. Open the course folder you cloned or downloaded from this
   repository (File, then Open Folder). *Why:* VS Code treats the open
   folder as your project — the file tree, the terminal and the Run button
   all work on that folder and nothing else.
2. In the file tree, open the `exercises/aab-0-01/` folder inside it.
   *Why:* every topic in this course keeps its exercise in its own folder,
   so you can always find the file a lesson is talking about.
3. Open `hello_name.py`. It contains one line, explained below.
4. Change the name inside the quote marks to your own name. Save the file
   (File, then Save, or Ctrl+S on Windows, Cmd+S on a Mac). *Why:* a
   program runs the file as it is saved on disk, not as it looks in an
   unsaved editor tab — the dot on an unsaved tab means your change is not
   in the file yet.
5. Run the file (the Run button, top right, or right-click the editor and
   choose Run Python File). The output panel should print a greeting with
   your name in it.

## The one line of code, explained line by line

The Beginner Code Rule applies to this file exactly as it applies to every
file in the course: each line is explained with what it does and why it is
there.

| Line | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `print("Hello, my name is REPLACE-WITH-YOUR-NAME")` | `print` shows the words inside the brackets on the screen. The words inside the quote marks are the exact words shown. | This is the whole proof: if this line runs and shows your name, your editor, your file and your Run button are all connected and working. Without it the file would run and show nothing, and you could not tell working from broken. |

## Check your work

From VS Code's integrated terminal (Terminal, then New Terminal), while
your course folder is open, run:

```
python check_aab_001.py
```

That command, explained: `python` is the program that runs Python files —
it is the tool that reads your file and carries out its lines. Naming
`check_aab_001.py` after it tells Python which file to run — without the
file name, Python would not know what you want it to do. (If `python`
answers "not found" on your machine, use `python3` — same tool, the other
common name for it; AAB 0.02 explains why both names exist.)

The check prints PASS when your greeting runs and shows a name that is no
longer the placeholder. It prints what it found and what to fix otherwise.
The check itself is explained line by line at the bottom of
`check_aab_001.py` — checks in this course are never magic either.

## Done when

- [ ] VS Code opens your course folder as a project.
- [ ] `hello_name.py` shows your own name, saved.
- [ ] Running the file prints your greeting.
- [ ] `python check_aab_001.py` prints PASS.

Keep this folder as it is — AAB 0.02 starts from a working editor.
