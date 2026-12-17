# Exercises

One folder per topic (`aab-P-TT/`), created as each topic's pre-production
pack lands: starter code, automated checks, and — after the attempt window —
the reference solution. Every lesson ends with its exercise; the exercise is
the course.

Phase 0's exercises together form the **Workshop Check**: editor open,
Python running from the terminal, the course environment built, and the
starter configuration answering from two different free models. Phase 1
assumes the Workshop Check is complete.

## Phase 0 — the Workshop Check (complete)

| Folder | Topic | Check part |
|---|---|---|
| `aab-0-01/` | VS Code from zero | Part 1: editor open, a file created, edited, saved and run |
| `aab-0-02/` | The terminal and Python | Part 2: Python proven from the terminal, hello script run by command |
| `aab-0-03/` | One project, one environment | Part 3: venv built from `requirements.txt`, starter versions printed |
| `aab-0-04/` | Your keys to the models | Part 4: keys safe in `.env`, starter configuration answered from two free models |

## Phase 1 — Your First Agents

| Folder | Topic | Exercise |
|---|---|---|
| `aab-1-01/` | Python, gently | Ask a name, greet it three different ways: printing, a variable, a list, a loop, a decision, a function |
| `aab-1-02/` | What an agent actually is | Sort eight everyday programs into chatbot / script / agent and defend each call in one line |
| `aab-1-03/` | Talking to a model | Change Penny's answers by changing nothing but her instructions: two instruction sets, one fixed question, one check that proves only the instructions moved |
| `aab-1-04/` | Prompts are instructions | Write instructions that make Penny politely refuse questions that are not about the house: one standing order saying what to do, what never to do, and showing an example, tested on two fixed house questions and two fixed off-topic questions |
| `aab-1-05/` | Tools and the loop | Do one tool call by hand, add a second tool, and run the loop that repeats the pattern: three stopping rules (a step limit, a clear done, a clear cannot), then remove the limit, watch the runaway, and put the limit back |
| `aab-1-06/` | When agents go wrong | Diagnose three broken traces from the repo: name each failure family (invention, wrong tool, or loop) and write one line of evidence from the trace itself for each call |

## Phase 2 — Agents That Actually Work

| Folder | Topic | Exercise |
|---|---|---|
| `aab-2-01/` | Tools done properly | Convert a hand-built tool to a proper definition (name, description written for the model, structured arguments) and show one error handled gracefully — returned as data, not a crash |
