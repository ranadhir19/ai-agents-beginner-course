# AAB 1.03 — Talking to a model

**Phase 1 · Build AI Agents — The Complete Beginner Course**

Talking to a model, in plain language, means sending it a short
list of written messages through a web doorway and reading the reply.
The doorway is called an **API** (a set of rules for how one program
asks another program for something — here, how your script asks a
model for an answer). The list you send is the **message list**. Each
message in the list has a **role** — a label saying who the message
is from and how much weight it carries. This course uses three roles:

- **system** — the standing instructions: who the helper is and how
  it should behave. It is set once, before the conversation starts.
- **user** — the question or request from the person asking.
- **assistant** — the model's own replies, which join the list as a
  conversation grows. Penny v0 sends only the first two; the reply
  you read back is an assistant message arriving.

One setting rides along with the list: **temperature** — in plain
words, how adventurous the model's word choices are. Low is steady
and predictable; high is livelier and less predictable. Penny uses
0.2: mostly steady, not robotic.

This exercise is a controlled experiment, in plain language: you
change **one thing at a time** and hold **everything else fixed**,
so if the result changes, you know the one thing you moved caused
it. Here the one thing is Penny's instructions. The question, the
temperature, and the model do not move.

All scenarios are fictional. Penny's household is invented for this
course.

## What this exercise proves

When this exercise passes, you have changed Penny's answers by
changing nothing but her instructions: two instruction sets, one
fixed question, and a check that proves the two message lists differ
only in the system message — so any difference in the answers came
from the instructions alone.

## Before you start

- Watch AAB 1.03 Parts 1–4 first. Every idea below was shown in the
  lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), your `.env` file with your free Groq
  key from AAB 0.04 beside the scripts (for the live runs), and
  about 25 minutes.

## The steps

1. Run Penny v0 offline, standing in `thread-project/stage-v0/`:
   `python penny.py --offline` — and read the shape it prints.
   *Why:* the offline run calls nothing and needs no key, so it is
   the free, safe proof that the starting point works.
2. Run Penny v0 live from the same folder: `python penny.py` — and
   read her original answer to the fixed question.
   *Why:* this is the answer your new instructions will be compared
   against; without a starting answer, a change proves nothing.
3. Open `talk.py` in the `exercises/aab-1-03/` folder and read the
   two instruction boxes: `INSTRUCTIONS_A` is Penny v0's original,
   given and fixed; `INSTRUCTIONS_B` is the placeholder you replace.
   *Why:* seeing both boxes side by side is the whole design — one
   fixed starting point, one version that is yours to write.
4. Replace the placeholder in `INSTRUCTIONS_B` with your own
   rewritten instructions, changing **only** the instructions. For
   example, make Penny answer as a careful housekeeper who always
   names where things are kept and adds one safety reminder. Leave
   `INSTRUCTIONS_A`, `QUESTION`, and `TEMPERATURE` exactly as they
   are, and save the file.
   *Why:* the placeholder is a stand-in, not an answer — and any
   second change (a new question, a new temperature) would make it
   impossible to say the instructions caused what changed.
5. Run the experiment offline, standing in this folder:
   `python talk.py --offline` — and compare the two message lists it
   prints, line by line.
   *Why:* this is the moment the experiment becomes visible — the
   lists are identical except for the system message content, and
   you can see that with your own eyes before spending a call.
6. Run the experiment live: `python talk.py` — and read both
   answers, A with the original instructions and B with yours.
   *Why:* the offline run proved the lists; only the live run can
   show that different instructions produce different answers from
   the same question, the same model, and the same temperature.
7. Run the check (next section) and fix anything it names.
   *Why:* the check re-proves, from the saved file, that only the
   instructions moved — your reading of the screen is not the proof;
   the check is.

## The code, explained line by line

The Beginner Code Rule applies to these files exactly as it applies
to every file in the course: each line is explained with what it
does and why it is there. The comments inside `talk.py` and
`check_aab_103.py` carry the same explanations beside the code.

| Line or block | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `ENDPOINT / KEY_NAME / MODEL` | The starter configuration from AAB 0.04: where to send, which key name to read, which free model to ask. | Without one fixed shape, a changed answer could have come from a changed doorway or model, and the experiment would prove nothing. |
| `INSTRUCTIONS_A = "You are Penny..."` | Penny v0's original system message, word for word — given and fixed. | Without a fixed starting point, there is nothing to compare your rewritten instructions against. |
| `INSTRUCTIONS_B = "REPLACE-WITH..."` | The placeholder for your own rewritten instructions — the one box you edit. | Without your own instructions here, there is no second version to compare and the check has nothing of yours to judge. |
| `QUESTION = "Where do we keep..."` | The one fixed user question both versions answer — given and fixed. | Without a fixed question, a different answer could have come from a different question, not from your instructions. |
| `TEMPERATURE = 0.2` | How adventurous the word choices are, low and steady — given and fixed. | Without holding it fixed, livelier or steadier wording could be mistaken for an effect of your instructions. |
| `load_env()` | Reads `NAME=value` lines from `.env`, skipping blank lines and notes. | Without it, keys in `.env` never reach the program and the live run reports a missing key every time. |
| `mask()` | Shows only the first 3 and last 2 characters of a key. | Without it, proving a key is loaded would mean printing the key — a leak. |
| `build_messages(instructions)` | Builds the message list for one set of instructions: system message first, then the fixed user question. | Without one builder shared by both versions, the two lists could be built differently and the experiment would no longer change only the instructions. |
| `ask(messages)` | Sends one message list with the fixed model and temperature, and returns the answer words from the reply. | Without it, the live run would repeat the whole sending recipe twice and the copies could drift apart. |
| `main()` — `--offline` branch | Prints both message lists, A and B, and calls nothing. | Without it, seeing that only the system line differs would cost a real model call every time. |
| `main()` — live branch | Asks both versions and prints both answers under their labels. | Without it, the point of the exercise — the answer moved when only the instructions moved — stays unseen. |
| The `if __name__ == "__main__":` doorway in `talk.py` | Runs `main()` only when the file is run directly. | Without it, the check could not load the boxes and the builder without the experiment running while it works. |
| `ORIGINAL_A / ORIGINAL_QUESTION / ORIGINAL_TEMPERATURE` in the check | The fixed values from Penny v0, held in the check itself. | Without its own copies, the check would have nothing independent to compare the saved file against. |
| The placeholder test in the check | Fails if `REPLACE-WITH` is still in `INSTRUCTIONS_B`. | Without it, an untouched starter file could look finished when the writing step never landed. |
| The structure tests in the check | Build both lists with `build_messages` and compare length, roles, and user content. | Without them, a structural change could hide beside the instructions change and the one-change claim would be unproven. |

## Check your work

From the terminal, standing in this folder, run:

```
python check_aab_103.py
```

That command, explained: `python` names the tool that runs Python
files; `check_aab_103.py` names the check in this folder. The check
loads your saved `talk.py` without running its doorway, so it needs
no key and makes no call.

The check prints PASS when `INSTRUCTIONS_A` is still Penny v0's
original word for word, your `INSTRUCTIONS_B` is a real, different
set of instructions of at least six words, the question and
temperature are still fixed, and the two message lists differ only
in the system message content. It prints what it found and what to
fix otherwise. The check itself is explained line by line inside
`check_aab_103.py` — checks in this course are never magic either.

## Done when

- [ ] Penny v0 run offline and live, and her original answer read.
- [ ] The placeholder in `INSTRUCTIONS_B` replaced with your own instructions, saved — with `INSTRUCTIONS_A`, `QUESTION`, and `TEMPERATURE` untouched.
- [ ] `python talk.py --offline` prints both message lists, differing only in the system message content.
- [ ] `python talk.py` prints two different answers, A and B, to the same fixed question.
- [ ] `python check_aab_103.py` prints PASS.

Keep this folder as it is — the message list you built here, system
first and user second, is the shape every later stage of Penny
grows from.
