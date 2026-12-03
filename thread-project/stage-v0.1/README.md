# Penny v0.1 — AAB 1.04 Prompts are instructions

What changes from v0: Penny gains a personality and house rules that
hold across questions, and she is asked a small list of questions —
including one that is not about the house, which her rules tell her to
refuse politely. Nothing else changes: same configuration shape, same
raw call, no tools, no memory, no loop yet.

All scenarios are fictional. Penny's household is invented for this course.

## Run it

1. Copy your `.env` file from stage-v0 (or AAB 0.04) into this folder.
2. `python penny.py` — or `python penny.py --offline` to call nothing.

## The new lines, explained

Only the lines that are new or changed from v0 are tabled here; every
unchanged line keeps its v0 explanation, which still applies word for word.

| Line or block | What it does, in plain language | Purpose — why it is there / what breaks without it |
|---|---|---|
| `HOUSE_RULES` list | Penny's standing rules, one plain sentence each: answer only house questions, keep answers short, never invent a place or a time, refuse off-topic questions politely | Without written rules, "be helpful" drifts from question to question; the list is what makes behaviour repeatable and checkable |
| `INSTRUCTIONS` built from the rules | Joins the personality sentence and every rule into the one system message | Without joining them into the message, the rules sit in the file as decoration the model never sees |
| `QUESTIONS` list | Three fixed questions: two about the house, one off-topic test | Without a fixed set including a refusal case, a learner cannot prove the rules hold — they can only hope |
| The `for` loop in `main()` | Asks each question in turn and prints question and answer together | Without it, each run tests one question and the refusal case is the one most likely never to be tried |
| `ask_penny(question)` parameter | The question is passed in instead of read from one fixed value | Without the parameter, asking a second question means editing the file between runs |

## The exercise this stage serves

Write one more house rule that changes an answer you can see, add one
question that tests it, and run. If the answer does not change, the rule
was a wish, not an instruction — rewrite it as something checkable.
That rewrite is the lesson of AAB 1.04.
