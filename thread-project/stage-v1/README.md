# Penny v1 — AAB 1.05 Tools and the loop

What changes from v0.1: Penny gains two tools — telling the time and
doing arithmetic — and the loop that uses them. The pattern is the
heart of the course, built slowly: the model asks for a tool, the code
runs it, the result goes back to the model, and the model answers.
Around that pattern sit the stopping rules: a maximum step count, a
clear "I am done", and a clear "I cannot" — so the loop stops on
purpose, not by luck. Every step is printed as a trace line, the
written record AAB 1.06 teaches learners to read.

All scenarios are fictional. Penny's household is invented for this course.

## Run it

1. Copy your `.env` file from stage-v0.1 into this folder.
2. Live: `python penny.py`
3. Offline demo (no key, no call): `python penny.py --offline` — the
   demo walks the exact same loop with three pretend tool requests
   written into this stage, so the loop, the trace and the step limit
   can be studied and broken safely before any real call is spent.

## The new lines, explained

Unchanged v0/v0.1 lines keep their earlier explanations.

| Line or block | What it does, in plain language | Purpose — why it is there / what breaks without it |
|---|---|---|
| `MAX_STEPS = 5` | The most tool rounds one question may take | Without a limit, a confused model can ask for tools forever — the runaway in the AAB 1.05 exercise is this line removed |
| `tool_now()` | Returns the current time as words | Without a real function behind the name, the model's tool request has nothing to run |
| `tool_add(a, b)` | Adds two numbers and returns the total | Without it, Penny would guess arithmetic — the exact invention the course teaches agents not to do |
| `TOOLS` dictionary | Maps each tool name the model may say to the function that runs it | Without the map, a requested name cannot be found — and an unknown name can be refused instead of crashing |
| `run_tool(name, args)` | Looks the name up, runs it, and returns the result as words; an unknown name returns a plain "I cannot" message | Without returning errors as words, one bad request ends the run instead of becoming something the model can react to |
| `TRACE` list and `trace()` | Appends one numbered line per event and prints it as it happens | Without the trace, when Penny goes wrong there is nothing to read — AAB 1.06 has no material |
| The loop in `run_agent()` | Repeats: ask the model, if it requests a tool run it and send the result back, if it answers in words stop, if steps run out stop and say so | Without the loop Penny is still a chatbot; without its two stop conditions she is a runaway waiting for a confusing question |
| `DEMO_REQUESTS` | Three pretend tool requests used only by `--offline` | Without a pretend path, studying the loop costs calls and a learner cannot safely remove the step limit to watch what happens |

## The exercise this stage serves

Run the offline demo. Then set `MAX_STEPS` to 0 in your own copy, run
again, and read the trace: the loop must stop and say it ran out of
steps, not hang and not crash. Put the limit back. The runaway, the
trace and the fix are the lesson of AAB 1.05 and 1.06 combined.
