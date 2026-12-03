# AAB 0.03 — One project, one environment

**Workshop Check, part 3 of 4.** Phase 0 · Build AI Agents — The Complete Beginner Course

## What this exercise proves

When this exercise passes, your course project has its own virtual
environment — its own separate toolbox — built from this folder's
requirements file, and a script inside that environment can name every
starter library and the version actually installed. Phase 1 builds every
agent inside this environment, so this is the ground it stands on.

## The idea, in plain language

A virtual environment (usually shortened to *venv*, pronounced "vee-env")
is a separate toolbox kept inside your project folder. Python programs use
add-on toolkits called *libraries*. If every project shares one global
toolbox, upgrading a library for one project can quietly break another.
One project, one environment means each project's tools live in its own
box, at its own versions, and no project can break another's. Creating the
box is a one-time, two-command job, shown in the lesson and repeated here.

## Before you start

- Workshop Check parts 1–2 complete. Python works from your terminal.
- About 15 minutes, and an internet connection for the install step only.
  The libraries are free; nothing here costs anything or needs an account.

## The commands, explained

Commands count as code under the Beginner Code Rule — what each does, and
why it is there.

| Command | What it does | Why it is there |
|---|---|---|
| `python -m venv .venv` | Builds a fresh virtual environment in a new folder named `.venv` inside the folder the terminal is standing in. `-m venv` means "run Python's built-in venv maker". | Creates the separate toolbox. The name `.venv` is the convention every later lesson assumes; the leading dot keeps it out of the way in file listings. Run it standing in your course folder, once. |
| `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux) | Switches this terminal window to use the environment's Python and its tools. Your prompt gains a `(.venv)` marker. | Creating the box is not using the box: until you activate, installs and runs still go to the global Python. You activate once per terminal window, every time you sit down to work. |
| `python -m pip install -r requirements.txt` | `pip` is Python's installer — the tool that fetches libraries. `-r requirements.txt` tells it: install every library named in that file, at the versions the file asks for. | This is how the course environment is built from a file instead of from memory: the file is the recipe, pip is the cook, and anyone with the file builds the identical environment. |

## The starter library set

`requirements.txt` in this folder names the course's starter set. A
requirements file is a shopping list for pip: one library per line.

| Line in `requirements.txt` | What the library is for, in plain language |
|---|---|
| `requests>=2.32` | Talking to web services: sending a request to an address on the web and reading the answer. Your agent's calls to a model travel this way when the course shows the raw call. The `>=2.32` means "version 2.32 or newer" — a floor, not a pin, so security fixes still arrive. |
| `httpx>=0.27` | A second, newer tool for the same job as `requests`, included because one model provider's official toolkit is built on it — the course shows both so neither is magic. |
| `python-dotenv>=1.0` | Reading a `.env` file — the private file where your keys live (AAB 0.04) — and handing its values to your program, so keys never have to be written inside code. |

Model-provider toolkits (often called SDKs — a software development kit is
just a ready-made wrapper around a service's web calls) are installed per
lesson, when a lesson first needs one, never before: an environment should
hold what the project uses, not everything it might.

## The steps

1. Open the terminal standing in your **course folder** (not this exercise
   folder). Create the environment: `python -m venv .venv`.
2. Activate it (command in the table above, for your system). Confirm the
   `(.venv)` marker appears in your prompt — no marker, no activation.
3. Build the environment from this folder's recipe:
   `python -m pip install -r exercises/aab-0-03/requirements.txt`.
   pip prints each library as it installs; errors here are almost always
   "not activated" (step 2) or "no internet" — both named in the lesson.
4. Run the version printer from inside the environment:
   `python exercises/aab-0-03/print_versions.py`. It prints each starter
   library and the version actually installed on your machine.
5. Run the check, still inside the environment:
   `python exercises/aab-0-03/check_aab_003.py`.

## `print_versions.py`, explained line by line

| Line | What it does | Why it is there |
|---|---|---|
| `from importlib import metadata` | Brings in Python's built-in tool for asking "what version of library X is installed here?" | The script must report the versions that are really installed in this environment — asking the installer records is the honest way to get them. |
| `LIBRARIES = ["requests", "httpx", "python-dotenv"]` | A list naming the three starter libraries, kept in one place. | The check in this folder reads the same names from `requirements.txt`; one list here means the printer and the recipe can be compared line by line. |
| `for name in LIBRARIES:` | Starts a loop: do the indented lines once for each library name in the list. | Three libraries, one set of instructions — writing the print three times by hand would invite three chances to mistype it. |
| `    print(name, metadata.version(name))` | Prints the library's name and the version the metadata tool reports for it. | This printed list is the exercise's deliverable: proof, in the environment's own words, of what was installed. |

## Check your work

The check confirms three things: the requirements file names exactly the
starter set, this check is itself running inside a virtual environment
(it can tell — an environment's Python lives under the project's `.venv`
folder), and every starter library imports and reports a version. If you
run it outside the environment it fails on purpose and tells you the
activation command — that failure is the lesson working, not a bug.

## Done when

- [ ] `.venv` exists in your course folder and your prompt shows `(.venv)`.
- [ ] pip installed the starter set from `requirements.txt` with no errors.
- [ ] `print_versions.py` prints all three libraries with versions.
- [ ] `check_aab_003.py` prints PASS from inside the environment.
