# AAB 1.05 — Tools and the loop

**Phase 1 · Build AI Agents — The Complete Beginner Course**

Until now Penny has only talked. This lesson gives her hands. A
**tool**, in plain language, is a function — a named piece of your
own code that does one job — which the model may **ask for by
name**. The model cannot run the tool. It can only ask. Your code
runs it, and the tool's result **goes back** to the model as words
the model can read, so its next answer can rest on something true
instead of something guessed. That is why the time tool matters:
a model that guesses the time will sometimes guess wrong and
sound sure; a model that asks for the time tool is told.

The pattern has four beats, and AAB 1.05 builds it **once, slowly,
by hand** before automating anything:

1. **The model asks** for a tool by name, with its arguments.
2. **The code runs it** — your code, not the model.
3. **The answer goes back** into the message list, as a message
   the model can read.
4. **The model answers** in words — or asks for another tool.

Only then is the pattern repeated by a **loop** — in plain
language, code that repeats a pattern until a stopping rule tells
it to stop. A loop with no stopping rule is not an agent; it is an
accident waiting for a confusing question. So this lesson teaches
the loop together with its three **stopping rules**:

- **A maximum step count.** After a fixed number of tool rounds,
  the loop stops and says it ran out of steps.
- **A clear "I am done".** The model signals it has enough, and
  the loop stops because the job finished.
- **A clear "I cannot".** A tool name the code does not know stops
  the loop with a refusal in words — never a guess, never a crash.

Penny v1, the thread-project stage for this lesson, is exactly
this shape: she checks the time and does arithmetic through
tools, inside a loop with a step limit. This exercise builds the
same shape in miniature — and then, deliberately, breaks it once,
safely, so you can watch what the step limit is for. You will
remove the useful limit, watch the **runaway** — a loop that keeps
going because nothing tells it to stop — and put the limit back.
The runaway is the lesson.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, you have done one tool call by hand,
added a second working tool and registered it so the model can
ask for it by name, run a loop that stops three different ways on
purpose, watched a runaway happen with the limit removed, and
restored the limit — with your own notes on the runaway saved.
The live lesson runs are what prove a real model chooses its
tools well; this exercise proves the machinery those choices
travel through.

## Before you start

- Watch AAB 1.05 Parts 1–4 first. Every idea below was shown in
  the lesson, in the same order.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 1.04 exercise,
  and about 30 minutes. The offline steps need no key and spend
  no calls.

## The steps

1. Open `loop_tools.py` in the `exercises/aab-1-05/` folder and
   read the fixed boxes first: `QUESTION`, `TEMPERATURE` at 0.2,
   `MAX_STEPS` at 5, and `DEMO_REQUESTS` (the pretend model's
   three requests: the time tool, the adding tool, then done).
   *Why:* the loop is only provable if you can see the exact
   question, the exact requests, and the exact limit it will be
   judged on — no surprises, and no moving them later.
2. Run the starter offline, standing in this folder:
   `python loop_tools.py --offline` — and read both parts: the
   hand step's four messages, then the loop's stop status and
   its tool results.
   *Why:* the offline run calls nothing and needs no key, so it
   is the free, safe proof of the whole shape — and in the
   starter you will see the loop stop early, at the adding
   tool that is not there yet, which is the work step 5
   exists to do.
3. Study the hand step in the printed list: system, user, the
   model's tool request, then the tool result going back.
   *Why:* this one slow pass is the entire agent pattern with
   nothing hidden; the loop in step 4 is only this, repeated —
   if the hand step is unclear, the loop will be too.
4. Read the loop's printed stop status in the starter: it says
   `cannot`, because the pretend model's second request names
   the adding tool, and that tool is not in the map yet — the
   loop stops on the clear "I cannot" instead of guessing.
   After step 5 adds the tool, the same run should instead
   reach the pretend model's last request and stop as `done`,
   its clear "I am done".
   *Why:* a loop that stops for the right reason is the point —
   each status names a different, honest reason for stopping,
   and you have now seen two of the three before adding a line.
5. Add the second tool. Finish `tool_add` so it returns the
   addition as words in the shape `18 plus 24 is 42.` for
   whatever two numbers it is given, and add the name `"add"`
   beside `tool_add` in the `TOOLS` map, exactly the way
   `"now"` sits beside `tool_now`. Save, and run
   `python loop_tools.py --offline` again: the loop's second
   tool result should now be the real sum, in words.
   *Why:* a tool the map cannot find is a tool the model can
   never ask for — finishing the function and registering its
   name are both halves of adding a tool, and this step does
   both, deliberately, where you can see them.
6. The runaway, on purpose. Change `MAX_STEPS` from 5 to 999 —
   a limit so large it is, for this demonstration, no useful
   limit at all — save, and run
   `python loop_tools.py --offline --endless`. Read the summary
   line and the note under it: the pretend model never says
   done, round after round goes by, and only the
   demonstration's built-in safety stop ends the run — the
   printed note says plainly that real code with no limit
   would have run on and on. Then **put `MAX_STEPS` back to
   5**, save, and replace the placeholder in
   `RUNAWAY_OBSERVATION` with at least 15 of your own words
   saying what happened and that you put the limit back.
   *Why:* a limit you have never seen missing is a rule you
   are trusting on someone else's word; a runaway you watched,
   counted, and then fixed yourself is a rule you understand.
   The safety stop exists so the watching is safe — never
   remove limits in code that spends real calls this way.
7. Run the check (next section) and fix anything it names.
   *Why:* the check re-proves, from the saved file, that the
   second tool works, the loop stops all three ways, and the
   limit is restored — your reading of the screen is not the
   proof; the check is.

## The code, explained line by line

The Beginner Code Rule applies to these files exactly as it
applies to every file in the course: each line is explained with
what it does and why it is there. The comments inside
`loop_tools.py` and `check_aab_105.py` carry the same explanations
beside the code.

| Line or block | What it does, in plain language | Why it is there — what breaks without it |
|---|---|---|
| `ENDPOINT / KEY_NAME / MODEL` in `loop_tools.py` | The starter configuration from AAB 0.04: where to send, which key name to read, which free model to ask. No free-tier numbers are written in the code, because those limits change. | Without one fixed shape, a changed result could have come from a changed doorway or model, and the lesson would prove nothing. |
| `QUESTION = "What time is it, and what is 18 plus 24?"` | The one fixed question the hand step and the loop both work on. | Without one fixed question, a good trace could have come from an easy question you picked, not from the loop working. |
| `TEMPERATURE = 0.2` | How adventurous the word choices are, low and steady — given and fixed. | Without holding it fixed and low, the same setup could behave differently from run to run, and nothing would repeat. |
| `MAX_STEPS = 5` | The stopping rule: the most tool rounds one question may take. Changed to 999 temporarily in step 6, restored to 5 after. | Without a limit, a model that never says it is done can ask for tools forever — the runaway is this line removed. |
| `DEMO_REQUESTS` | The pretend model's three requests, in order: the time tool, the adding tool, then done. | Without a pretend model, studying the loop costs a real call every time, and the runaway cannot be watched safely. |
| `RUNAWAY_OBSERVATION = "REPLACE-WITH..."` | The placeholder for your own notes on the step 6 runaway — one of the boxes you edit. | Without your own words here, there is no record that the runaway — the heart of this lesson — actually happened for you. |
| `tool_now()` | Tool 1, given: returns the current time as words, read from this computer's clock. | Without a real function behind the name, the model's request to know the time would have nothing true to run, and it would guess. |
| `tool_add(a, b)` | Tool 2, yours to finish: should add the two numbers given in and return the total as words, in the shape "18 plus 24 is 42." | Without a real addition here, Penny guesses arithmetic — and a guessed sum that looks right teaches exactly the wrong habit. |
| `TOOLS` dictionary | Maps each tool name the model may say to the function that runs it: `now` given, `add` added by you in step 5. | Without the map, a requested name cannot be found — and a name not in the map can be refused instead of guessed at. |
| `run_tool(name, args)` | Looks the name up, runs it with its arguments, and returns the result as words; an unknown name returns a plain "I cannot" message. | Without returning errors as words, one bad request ends the run in a crash instead of becoming something the loop can stop on, cleanly. |
| `one_tool_call_by_hand()` | One tool call, slowly: starts the message list, records the model's request for the time tool, runs it with this file's code, and puts the result back as a message with the role `tool`. | Without doing it once by hand, the loop is magic; done once by hand, the loop is only this same pattern, repeated. |
| `run_loop(requests, max_steps)` | Repeats the hand pattern over the requests given in, counting rounds: a tool request runs and its result is collected; `done` stops it as done; an unknown name stops it as cannot; reaching the limit stops it as out_of_steps. | Without the loop, every tool call is a hand step forever; without its three ways of stopping, the loop is a runaway waiting for a model that never says it is done. |
| `DEMO_SAFETY_STOP = 20` and `run_endless_demo()` | The runaway demonstration: a pretend model that never says done, run under whatever `MAX_STEPS` currently says, but never past 20 rounds — with a printed note saying real no-limit code would not have stopped there. | Without a safety stop, the runaway lesson itself would be the runaway — a program the learner has to kill by force. |
| `main()` — `--offline` branch | Prints the hand step's message list, then runs the loop over `DEMO_REQUESTS` and prints its stop status and results. Calls nothing. | Without it, seeing the pattern — ask, run, answer goes back, repeat, stop on purpose — would cost a real model call every time. |
| `main()` — `--endless` branch | Runs the runaway demonstration of step 6, offline and capped. | Without its own branch, the runaway could only be watched by breaking the real loop run. |
| The `if __name__ == "__main__":` doorway in `loop_tools.py` | Runs `main()` only when the file is run directly. | Without it, the check could not load the boxes and functions without the exercise running while it works. |
| `FIXED_QUESTION / FIXED_TEMPERATURE / FIXED_MAX_STEPS / FIXED_DEMO_REQUESTS` in the check | The fixed values from the starter, held in the check itself — with `FIXED_MAX_STEPS` at its restored value, 5. | Without its own copies, the check would have nothing independent to compare the saved file against. |
| The tool tests in the check | Run `tool_add` on two different pairs and `run_tool` through the map, and require an unknown name to come back as an "I cannot" in words. | Without them, a tool that recites one memorised sum, or a map that was never updated, could pass on shape alone. |
| The loop tests in the check | Run `run_loop` three ways: the fixed requests must end done with two results, ten requests under a limit of 3 must end out_of_steps with three results, and an unknown tool must end cannot with none. | Without them, a loop that only works on the happy path — and never actually stops on purpose — could pass, and stopping on purpose is the lesson. |

## Check your work

From the terminal, standing in this folder, run:

```
python check_aab_105.py
```

That command, explained: `python` names the tool that runs Python
files; `check_aab_105.py` names the check in this folder. The check
loads your saved `loop_tools.py` without running its doorway, so
it needs no key and makes no call.

The check prints PASS when the second tool is finished and
registered — `tool_add` adds and returns the sum as words, through
the map and through `run_tool` — an unknown tool comes back as a
plain "I cannot", the hand step returns its four messages in
order with the time tool's real result in the tool message, the
loop finishes the fixed requests as `done`, stops `out_of_steps`
at its limit, and stops as `cannot` on an unknown tool, and
`MAX_STEPS` is restored to 5 with your own runaway notes of at
least 15 words saved. It prints what it found and what to fix
otherwise. Be clear about the honest limit: the check proves the
tools, the hand step, and the loop's three stopping rules work
with a pretend model; whether a live model asks for the right
tools is proven by the live runs in AAB 1.05 Parts 3–4, not by
this check. The check itself is explained line by line inside
`check_aab_105.py` — checks in this course are never magic either.

## Done when

- [ ] The fixed boxes read, and `python loop_tools.py --offline` run on the starter, with the hand step's four messages and the loop's stop status seen.
- [ ] The hand step understood in order: the model asks, the code runs it, the answer goes back.
- [ ] `tool_add` finished and `"add"` registered in `TOOLS`, saved, with `QUESTION`, `TEMPERATURE` and `DEMO_REQUESTS` untouched — and the offline run now showing the real sum as the loop's second result.
- [ ] The runaway watched in step 6 (`MAX_STEPS` at 999, `--endless` run, the summary and its honest note read), `MAX_STEPS` put back to 5, and `RUNAWAY_OBSERVATION` replaced with at least 15 of your own words.
- [ ] `python check_aab_105.py` prints PASS.

Keep this folder as it is — the pattern you built here by hand, a
tool asked for by name and run by code inside a loop that stops
on purpose, is the pattern every agent in the rest of this
course is made of.
