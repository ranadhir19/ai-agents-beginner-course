# AAB 1.04 — Prompts are instructions

**Phase 1 · Build AI Agents — The Complete Beginner Course**

In AAB 1.03 you learned that the first message in the list — the
**system** message — carries Penny's instructions. This lesson gives
that message its proper name and its proper job. A **prompt**, in
plain language, is the written instruction you send a model: what
you are asking it to do, in words. And an **instruction**, in plain
language, is a **standing order** — an order written once, in
advance, that stays in force for every question that follows, the
way a house-sitter's note on the fridge door governs the whole
weekend, not just the first evening. Penny's system message is a
standing order: you write it once, and it rides with every question,
house question and off-topic question alike.

A standing order that works has three parts, and AAB 1.04 teaches
all three:

1. **Say what to do.** Name the job, positively: answer questions
   about the house.
2. **Say what never to do.** Name the boundary, and what to do at
   the boundary instead: never answer a question that is not about
   the house — refuse it, politely.
3. **Show an example.** Do not only describe the behaviour; show
   one finished instance of it, so the model can copy the shape.
   Here is one, in the shape your own instructions will use:

   > Example: if someone asks "Where do we keep the spare house
   > key?", answer with where it is kept, in plain words.

Only now that you have seen an example can the technique be named:
showing a model a small number of finished examples inside the
instructions, so it copies their shape, is called **few-shot**
prompting — "few" because a handful of examples is enough, "shot"
because each example is one shot at showing the behaviour. One
example is the smallest useful handful, and it is what this
exercise uses.

One more idea holds the whole exercise together:
**repeatability** — in plain language, getting the same behaviour
when you run the same setup again. Repeatability is why this
exercise holds everything fixed except your words: the **same
instructions** ride with every question, the questions themselves
are **fixed** (two about the house, two not), and the
**temperature** — how adventurous the model's word choices are —
stays **low** at 0.2, steady rather than lively. Change any of
those three and a different result could have come from the change
instead of from your instructions.

All scenarios are fictional. Penny's household is invented for this
course.

## What this exercise proves

When this exercise passes, you have written one standing order that
carries all three parts — what to do, what never to do, and a shown
example — and a check has proven those parts are present in your
saved words, the four questions and the temperature are still
fixed, and the message lists are built the shape AAB 1.03 taught.
The live run is what proves the model's behaviour: the house
questions answered, the off-topic questions politely refused.

## Before you start

- Watch AAB 1.04 Parts 1–4 first. Every idea below was shown in the
  lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), your `.env` file with your free Groq
  key from AAB 0.04 beside the scripts (for the live run), the
  finished AAB 1.03 exercise, and about 25 minutes.

## The steps

1. Open `refuse.py` in the `exercises/aab-1-04/` folder and read
   the fixed boxes first: `HOUSE_QUESTIONS` (the two questions
   Penny should answer), `OFF_TOPIC_QUESTIONS` (the two she should
   refuse), and `TEMPERATURE` at 0.2.
   *Why:* the test is only fair if you can see the exact questions
   your standing order will be judged on — no surprises, and no
   moving them later.
2. Run the starter offline, standing in this folder:
   `python refuse.py --offline` — and read the four message lists
   it prints.
   *Why:* the offline run calls nothing and needs no key, so it is
   the free, safe proof that every list carries the same system
   message — the standing order — with a different question under
   it each time.
3. Replace the placeholder in the `INSTRUCTIONS` box with your own
   instructions, changing **only** the instructions. Your words
   must carry all three parts: say what Penny should do (answer
   questions about the house), say what she must never do (answer
   anything else — refuse those, politely), and show an example
   starting with `Example:` that includes an example question
   ending in a question mark. Write at least 20 words. Leave the
   questions and `TEMPERATURE` exactly as they are, and save the
   file.
   *Why:* the placeholder is a stand-in, not an answer — and any
   second change (a moved question, a moved temperature) would
   make it impossible to say your instructions caused what changed.
4. Run your version offline: `python refuse.py --offline` — and
   check that all four lists now carry your instructions as the
   system message.
   *Why:* this is the standing order made visible — one set of
   words, written once, riding with all four questions before a
   single call is spent.
5. Run it live: `python refuse.py` — and read all four answers.
   The two house questions should be answered; the two off-topic
   questions should be politely refused.
   *Why:* the offline run proved the lists; only the live run can
   show the model following the order — answering inside the
   boundary and refusing, politely, outside it.
6. If a live answer disappoints — a house question refused, or an
   off-topic question answered — improve the instructions, not the
   questions: make the boundary clearer, or make your shown
   example closer to the case that failed, then run live again.
   *Why:* the questions and temperature are fixed on purpose, so
   the instructions are the one lever you are learning to pull —
   and pulling it deliberately is the skill this lesson teaches.
7. Run the check (next section) and fix anything it names.
   *Why:* the check re-proves, from the saved file, that your
   instructions carry the three parts and nothing fixed has moved
   — your reading of the screen is not the proof; the check is.

## The code, explained line by line

The Beginner Code Rule applies to these files exactly as it applies
to every file in the course: each line is explained with what it
does and why it is there. The comments inside `refuse.py` and
`check_aab_104.py` carry the same explanations beside the code.

| Line or block | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `ENDPOINT / KEY_NAME / MODEL` in `refuse.py` | The starter configuration from AAB 0.04: where to send, which key name to read, which free model to ask. | Without one fixed shape, a changed answer could have come from a changed doorway or model, and the lesson would prove nothing. |
| `INSTRUCTIONS = "REPLACE-WITH..."` | The placeholder for your own standing order — the one box you edit. | Without your own instructions here, Penny has no standing order to follow and the check has nothing of yours to judge. |
| `HOUSE_QUESTIONS = [...]` | The two fixed questions about the house that Penny should answer — given and fixed. | Without fixed house questions, a good answer could have come from an easy question you picked, not from your instructions. |
| `OFF_TOPIC_QUESTIONS = [...]` | The two fixed questions that are not about the house, which Penny should politely refuse — given and fixed. | Without fixed off-topic questions, a refusal could have come from a question nobody would expect her to answer anyway. |
| `TEMPERATURE = 0.2` | How adventurous the word choices are, low and steady — given and fixed. | Without holding it fixed and low, the same instructions could refuse one run and answer the next, and nothing would repeat. |
| `load_env()` | Reads `NAME=value` lines from `.env`, skipping blank lines and notes. | Without it, keys in `.env` never reach the program and the live run reports a missing key every time. |
| `mask()` | Shows only the first 3 and last 2 characters of a key. | Without it, proving a key is loaded would mean printing the key — a leak. |
| `build_messages(question)` | Builds the message list for one question: the system message carrying `INSTRUCTIONS` first, then the user message carrying the question given in. | Without one builder shared by all four questions, the four lists could be built differently and a different answer could have come from the list shape instead of the question. |
| `ask(messages)` | Sends one message list with the fixed model and temperature, and returns the answer words from the reply. | Without it, the live run would repeat the whole sending recipe four times and the copies could drift apart. |
| `main()` — `--offline` branch | Prints the message list for all four fixed questions and calls nothing. | Without it, seeing that the same instructions ride with every question would cost a real model call every time. |
| `main()` — live branch | Asks all four questions in order and prints each question with its answer. | Without it, the point of the exercise — house questions answered, off-topic questions politely refused, under one standing order — stays unseen. |
| The `if __name__ == "__main__":` doorway in `refuse.py` | Runs `main()` only when the file is run directly. | Without it, the check could not load the boxes and the builder without the exercise running while it works. |
| `FIXED_HOUSE_QUESTIONS / FIXED_OFF_TOPIC_QUESTIONS / FIXED_TEMPERATURE` in the check | The fixed values from the starter, held in the check itself. | Without its own copies, the check would have nothing independent to compare the saved file against. |
| The placeholder test in the check | Fails if `REPLACE-WITH` is still in `INSTRUCTIONS`. | Without it, an untouched starter file could look finished when the writing step never landed. |
| The word tests in the check | Fail unless `INSTRUCTIONS` is at least 20 words and names the house, says to answer, says to refuse, and asks for that refusal politely. | Without them, a standing order missing one of its parts — no boundary, or a rude one — could pass on shape alone. |
| The example test in the check | Fails unless `INSTRUCTIONS` contains `example:` with a question mark after it. | Without it, instructions that only describe the behaviour, with no shown example question, could pass — and showing an example is one of the three parts. |
| The structure tests in the check | Build a list with `build_messages` and compare its length, its roles, its user content, and its system content. | Without them, a builder that swaps the question or rewrites the instructions could hide beside good words, and the lists sent live would not be the lists you read. |

## Check your work

From the terminal, standing in this folder, run:

```
python check_aab_104.py
```

That command, explained: `python` names the tool that runs Python
files; `check_aab_104.py` names the check in this folder. The check
loads your saved `refuse.py` without running its doorway, so it
needs no key and makes no call.

The check prints PASS when the placeholder is gone, your
`INSTRUCTIONS` carry at least 20 words and all three parts — they
say what Penny should do (answer questions about the house), what
she must never do (answer anything else; refuse those politely
instead), and they show an example with an example question — the
four questions and the temperature are still fixed, and
`build_messages` puts your instructions in the system message and
the question passed in in the user message. It prints what it found
and what to fix otherwise. Be clear about the honest limit: the
check proves your instructions carry the three required parts;
whether the model follows them is proven by the live run, not by
this check. The check itself is explained line by line inside
`check_aab_104.py` — checks in this course are never magic either.

## Done when

- [ ] The four fixed boxes read, and `python refuse.py --offline` run on the starter, with the same system message seen in all four lists.
- [ ] The placeholder in `INSTRUCTIONS` replaced with your own instructions of at least 20 words, carrying all three parts — what to do, what never to do with a polite refusal, and a shown example — saved, with the questions and `TEMPERATURE` untouched.
- [ ] `python refuse.py --offline` prints all four message lists carrying your instructions.
- [ ] `python refuse.py` prints four answers: the two house questions answered, the two off-topic questions politely refused.
- [ ] `python check_aab_104.py` prints PASS.

Keep this folder as it is — the standing order you wrote here, one
set of instructions that answers inside a boundary and refuses
politely outside it, is the shape every later instruction you give
Penny will be judged against.
