#!/usr/bin/env python3
"""AAB 1.05 exercise starter: tools and the loop.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 1-7): first watch one tool call done
by hand, slowly; then add the second tool, run the loop that
repeats the pattern, deliberately remove the step limit to watch
the runaway, and put the limit back. All scenarios are fictional.
"""

# `argparse` reads the switches typed after the file name
# (--offline and --endless).
# Purpose: without it, there is no free way to study the hand step,
# the loop, or the runaway before spending a real model call.
import argparse

# `os` reads environment values: the shelf load_env() fills from .env.
# Purpose: without it, the key would have to be written in the code -
# the one rule this course never breaks.
import os

# `sys` stops the program cleanly and carries the exit code back to
# the terminal.
# Purpose: without it, the terminal cannot tell a finished run from
# a failed one.
import sys

# `datetime` reads the clock on this computer.
# Purpose: without it, the time tool would have no real time to
# return, and Penny would be guessing - the thing tools exist to stop.
from datetime import datetime

# `Path` names files the same way on Windows, Mac and Linux.
# Purpose: without it, finding the .env file beside this script would
# differ on every computer.
from pathlib import Path

# The folder this script lives in; the .env file sits beside it.
# Purpose: without it, the script only finds .env when it is run from
# one exact folder.
HERE = Path(__file__).resolve().parent

# The starter configuration shape from AAB 0.04: the web address
# requests go to, the .env name the key is stored under, and the
# free model to ask. These are fixed for this exercise. No free-tier
# numbers are written here, because free-tier limits change and a
# number printed in code would quietly become wrong.
# Purpose: without one fixed shape, a changed result could have come
# from a changed doorway or model, and the lesson would prove nothing.
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
KEY_NAME = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-20b"

# The one fixed question this exercise works on. This box is GIVEN
# and fixed - do not edit it.
# Purpose: without one fixed question, a good trace could have come
# from an easy question you picked, not from the loop working.
QUESTION = "What time is it, and what is 18 plus 24?"

# Temperature in plain words: how adventurous the word choices are.
# 0.2 is mostly steady, not robotic. This value is fixed here.
# Purpose: without holding it fixed and low, the same setup could
# behave differently from run to run, and nothing would repeat.
TEMPERATURE = 0.2

# The stopping rule, in plain words: the most tool rounds one
# question may take before the loop stops and says so. This value
# is GIVEN as 5. In step 6 you will temporarily change it to watch
# the runaway - and then you MUST put 5 back, because the finished
# exercise, and its check, require the limit in place.
# Purpose: without a limit, a model that never says it is done can
# ask for tools forever - the runaway is this line removed.
MAX_STEPS = 5

# The pretend tool requests the offline runs walk through, in order:
# first the time tool, then the adding tool, then the words "done",
# which are the model's clear "I am done" signal to the loop. This
# box is GIVEN and fixed - do not edit it.
# Purpose: without a pretend model, studying the loop would cost a
# real call every time, and the runaway could not be watched safely.
DEMO_REQUESTS = [
    ("now", {}),
    ("add", {"a": 18, "b": 24}),
    ("done", {}),
]

# YOUR RUNAWAY NOTES go in this box, in step 6 - AFTER you have done
# the runaway experiment and put MAX_STEPS back to 5. Replace the
# placeholder with at least 15 of your own words saying what
# happened with no useful limit, and that you put the limit back.
# Purpose: without your own words here, there is no record that the
# runaway - the heart of this lesson - actually happened for you.
RUNAWAY_OBSERVATION = "REPLACE-WITH-YOUR-RUNAWAY-NOTES"


# This doorway-block defines load_env: it reads NAME=value lines from
# the .env file beside this script and places them on the environment
# shelf, skipping blank lines and notes.
# Purpose: without it, keys saved in .env never reach the program.
def load_env():
    # Name the .env file beside this script.
    # Purpose: without this exact path, the reader would look in
    # whatever folder the terminal happens to be standing in.
    env_file = HERE / ".env"
    # If there is no .env file, say so by returning False and stop.
    # Purpose: without this guard, a missing file becomes a crash
    # instead of a plain yes-or-no answer the caller can print.
    if not env_file.exists():
        return False
    # Read the file one line at a time.
    # Purpose: without the loop, only the first line would be read.
    for line in env_file.read_text(encoding="utf-8").splitlines():
        # Trim stray spaces from the ends of the line.
        # Purpose: without it, a name with a trailing space would
        # never match the name the program asks for.
        line = line.strip()
        # Skip blank lines, notes starting with #, and lines with no =.
        # Purpose: without this skip, a note would be mistaken for a
        # setting and could break the reader.
        if not line or line.startswith("#") or "=" not in line:
            continue
        # Split each remaining line into its name and value at the =.
        # Purpose: without the split, the program cannot tell the name
        # to store from the secret it holds.
        name, value = line.split("=", 1)
        # Store the pair only if that name is not set yet.
        # Purpose: without setdefault, a value already set on the
        # computer would be silently overwritten by the file.
        os.environ.setdefault(name.strip(), value.strip())
    # Report that the file was found and read.
    # Purpose: without this return, the caller cannot print whether a
    # .env file was found at all.
    return True


# This doorway-block defines mask: it shows that a key exists without
# showing the key itself - first 3 characters and last 2 only.
# Purpose: without it, proving a key is loaded would mean printing
# the key, and printing a key is a leak.
def mask(value):
    # A missing, placeholder, or very short value counts as not set.
    # Purpose: without this test, a placeholder would be dressed up
    # to look like a real, working key.
    if not value or "PASTE-YOUR" in value or len(value) <= 8:
        return "(not set)"
    # Show only the two safe ends of the key.
    # Purpose: without this trimmed shape, the full secret would
    # appear on screen and in any screenshot of the run.
    return f"{value[:3]}...{value[-2:]}"


# This doorway-block defines build_messages: it builds the starting
# message list for the fixed question - the system message carrying
# the instructions first, then the user message carrying QUESTION.
# Purpose: without the same starting list every time, the hand step
# and the loop could start from different places and prove nothing.
def build_messages(question):
    # Return two messages, in order: system, then user.
    # Purpose: without both roles in this order, Penny would have
    # either no standing order or no question to answer.
    return [
        {"role": "system", "content": "You are Penny, a friendly household helper."},
        {"role": "user", "content": question},
    ]


# TOOL 1 - GIVEN. This doorway-block defines tool_now: it returns
# the current time as words. A tool, in plain language, is a
# function the model may ask for by name: the model cannot run it;
# your code runs it, and the result goes back to the model as words.
# Purpose: without a real function behind the name, the model's
# request to know the time would have nothing true to run.
def tool_now():
    # Read this computer's clock and shape it as one plain sentence.
    # Purpose: without this line, the tool returns nothing and the
    # model would have to guess the time - an invented answer.
    return datetime.now().strftime("It is %H:%M on %A %d %B %Y.")


# TOOL 2 - YOURS TO FINISH, in step 5. This doorway-block defines
# tool_add: it should add the two numbers given in and return the
# total as words, in exactly this shape: "18 plus 24 is 42."
# Replace the placeholder return line with the real addition.
# Purpose: without a real addition here, Penny guesses arithmetic -
# and a guessed sum that looks right teaches exactly the wrong habit.
def tool_add(a, b):
    # PLACEHOLDER - replace this line with the real addition, shaped
    # as words: the first number, "plus", the second number, "is",
    # then the total of the two numbers added together.
    # Purpose of replacing it: the placeholder proves nothing; the
    # real line is the second tool this lesson asks you to add.
    return "REPLACE-WITH-THE-REAL-ADDITION"


# The tool map: each tool name the model may say, beside the
# function that runs when that name is asked for. TOOL 1 is given.
# In step 5 you add TOOL 2 to this map: the name "add" beside the
# tool_add function above - exactly the way "now" sits beside
# tool_now. Change nothing else in this map.
# Purpose: without the map, a requested name cannot be found - and
# a name that is not in the map can be refused, never guessed at.
TOOLS = {"now": tool_now}


# This doorway-block defines run_tool: it looks one requested name
# up in TOOLS, runs the function it finds with the arguments given
# in, and returns the result as words. A name that is not in the map
# returns a plain "I cannot" message as words, instead of crashing.
# Purpose: without returning the refusal as words, one bad request
# would end the run instead of becoming something the model - and
# the loop - can react to. That "I cannot" is a stopping rule.
def run_tool(name, args):
    # If the name is not in the map, return the refusal as words.
    # Purpose: without this guard, an unknown name becomes a crash.
    if name not in TOOLS:
        return f"I cannot run a tool called {name}."
    # The adding tool needs its two numbers, read from the arguments
    # with 0 as the fallback for a missing one.
    # Purpose: without reading the arguments, the tool would add
    # numbers nobody asked for.
    if name == "add":
        return TOOLS[name](args.get("a", 0), args.get("b", 0))
    # Every other tool in this exercise takes no arguments.
    # Purpose: without this plain call, the time tool never runs.
    return TOOLS[name]()


# This doorway-block defines one_tool_call_by_hand: ONE tool call,
# done slowly, in the open, exactly as AAB 1.05 Part 2 builds it.
# It starts from the message list, pretends the model asks for the
# time tool (offline, no call is spent), runs that tool with this
# file's own code, and puts the result back into the list as a new
# message - the answer going back. It returns the finished list.
# Purpose: without doing it once by hand, the loop below is magic;
# done once by hand, the loop is only this same pattern, repeated.
def one_tool_call_by_hand():
    # Start from the same two messages every run starts from.
    # Purpose: without the starting list, there is nothing for the
    # model's request to be added to.
    messages = build_messages(QUESTION)
    # Step 1 - the model asks: add a message recording that the
    # model requested the tool named "now", with no arguments.
    # Purpose: without this record, the request that caused the tool
    # to run would be invisible in the list the model later reads.
    messages.append({"role": "assistant", "content": "tool request: now {}"})
    # Step 2 - the code runs it: this file's code, not the model,
    # runs the tool and keeps the result as words.
    # Purpose: without this line, nobody runs the tool at all - the
    # model can only ask; it cannot act.
    result = run_tool("now", {})
    # Step 3 - the answer goes back: add the result to the list as a
    # message with the role "tool", so the model can read it next.
    # Purpose: without this message, the model never learns what the
    # tool found, and it would answer the time question by guessing.
    messages.append({"role": "tool", "content": result})
    # Return the finished list for printing and for the check.
    # Purpose: without the return, the hand step could not be read,
    # printed, or proven by anyone.
    return messages


# This doorway-block defines run_loop: the loop that repeats the
# hand pattern. It walks the requests given in, one round at a time:
# a tool request is run and its result collected; the request named
# "done" stops the loop with the status "done" (the clear "I am
# done"); an unknown tool name stops it with the status "cannot"
# (the clear "I cannot"); and if the rounds reach max_steps first,
# it stops with the status "out_of_steps" and says so. It returns
# the status and the list of tool results, in order.
# Purpose: without the loop, every tool call is a hand step forever;
# without its three ways of stopping, the loop is a runaway waiting
# for a model that never says it is done.
def run_loop(requests, max_steps=MAX_STEPS):
    # Start with no results collected yet.
    # Purpose: without an empty list to collect into, the results of
    # the rounds would have nowhere to gather, in order.
    results = []
    # Walk the requests one at a time, counting the rounds so the
    # step limit can be enforced. The counter starts at 1.
    # Purpose: without the counter, there is no step limit to reach,
    # and the stopping rule this lesson exists to teach is gone.
    for step, (name, args) in enumerate(requests, start=1):
        # If this round is beyond the limit, stop before running
        # anything else and report that the steps ran out.
        # Purpose: without this test at the top of the round, the
        # limit would be a wish, not a rule the code obeys.
        if step > max_steps:
            return "out_of_steps", results
        # The clear "I am done": the request named "done" is not a
        # tool at all - it is the model saying it has enough.
        # Purpose: without a done signal, a finished model and a
        # stuck model look exactly the same to the loop.
        if name == "done":
            return "done", results
        # The clear "I cannot": a name that is not in the tool map
        # stops the loop instead of being guessed at or retried.
        # Purpose: without this stop, the loop could ask for the same
        # impossible tool on every round until the limit saves it.
        if name not in TOOLS:
            return "cannot", results
        # A real tool request: run it and collect its result words.
        # Purpose: without this line, the loop watches requests go
        # by and Penny never actually does anything.
        results.append(run_tool(name, args))
    # Every request was walked without a done signal: if the limit
    # was reached exactly, the steps ran out; otherwise the requests
    # simply ended, which this exercise also reports as out of steps
    # only when the limit was the reason - see the check's wording.
    # Purpose: without a final return, a caller could not tell a
    # finished loop from one that fell off the end of its list.
    if len(requests) >= max_steps and requests:
        return "out_of_steps", results
    return "done", results


# The demonstration safety stop for the runaway experiment, used
# ONLY by --endless below. Honest wording matters here: real code
# with its limit truly removed and a model that never says done
# would run on and on - it would not stop at 20. This number exists
# so the lesson can be watched on a real computer without a run
# that never ends; the printed trace says so, out loud, at the stop.
# Purpose: without a safety stop, the runaway lesson itself would
# be the runaway - a program the learner has to kill by force.
DEMO_SAFETY_STOP = 20


# This doorway-block defines run_endless_demo: the runaway, watched
# safely. It asks a pretend model that NEVER says done - every round
# it requests the time tool again - through run_loop's pattern with
# the step limit set by the MAX_STEPS box the learner has changed.
# Purpose: without a pretend model that never finishes, there is no
# runaway to watch, and the value of the limit stays a claim.
def run_endless_demo():
    # Build twenty-five identical time requests - more than any
    # honest limit in this exercise, and more than the safety stop.
    # Purpose: without more requests than the limit, the loop would
    # end because the list ended, not because a rule stopped it.
    requests = [("now", {})] * 25
    # Run the loop with the limit exactly as the MAX_STEPS box now
    # reads, capped for the demonstration at the safety stop.
    # Purpose: without reading MAX_STEPS, changing the box in step 6
    # would change nothing, and the experiment would prove nothing.
    limit = min(MAX_STEPS, DEMO_SAFETY_STOP)
    status, results = run_loop(requests, max_steps=limit)
    # Print the shape of what happened: the limit in force, how many
    # tool rounds ran, and how the loop stopped.
    # Purpose: without this summary, the learner watches lines scroll
    # and learns nothing countable from the runaway.
    print(f"endless demo: limit in force={limit} rounds run={len(results)} stopped as: {status}")
    # If the safety stop was the limit in force, say so honestly:
    # with no safety stop and no step limit, this would not have
    # stopped here.
    # Purpose: without this sentence, the demonstration would claim
    # a clean ending the real runaway does not have.
    if MAX_STEPS > DEMO_SAFETY_STOP:
        print("Note: the demonstration safety stop ended this run at "
              f"{DEMO_SAFETY_STOP} rounds. Real code with no limit "
              "and a model that never says done would run on and on.")
    # Finish successfully: the demonstration itself completed.
    # Purpose: without an explicit success code, the terminal cannot
    # tell a finished demonstration from a failed one.
    return 0


# This doorway-block defines main: it reads the switches, loads .env,
# and then either walks the hand step and the loop offline (calling
# nothing), walks the runaway demonstration (--endless), or explains
# the live path.
# Purpose: without it, the definitions above would sit unused and
# running this file would show nothing at all.
def main():
    # Build the switch reader and give this program its name line.
    # Purpose: without it, the switches typed after the file name
    # would be ignored.
    parser = argparse.ArgumentParser(description="AAB 1.05 tools and loop exercise")
    # Add the --offline switch as a yes-or-no flag.
    # Purpose: without it, there is no free proof run that calls
    # nothing and needs no key.
    parser.add_argument("--offline", action="store_true")
    # Add the --endless switch for the runaway demonstration.
    # Purpose: without it, the runaway could only be watched by
    # breaking the real loop - this switch watches it on purpose.
    parser.add_argument("--endless", action="store_true")
    # Read the switches the learner actually typed.
    # Purpose: without this line, the flags above are defined but
    # never looked at.
    args = parser.parse_args()

    # Load .env and keep whether it was found, so it can be printed.
    # Purpose: without loading first, the key state printed below
    # would be read from an empty shelf.
    found = load_env()
    # Print whether the .env file was found beside this script.
    # Purpose: without this line, a missing .env would be invisible.
    print(f".env file found: {found}")

    # Endless branch: the runaway demonstration, offline and safe.
    # Purpose: without its own branch, the runaway would have to be
    # produced by damaging the normal loop run.
    if args.endless:
        return run_endless_demo()

    # Offline branch: print the hand step, then the loop trace.
    # Purpose: without it, seeing the pattern would cost a real call.
    if args.offline:
        # Print the masked key state, so the setup is visible safely.
        # Purpose: without mask, this proof line would either hide
        # the key state entirely or leak the key itself.
        key = os.environ.get(KEY_NAME, "")
        print(f"loop_tools: model={MODEL} key={mask(key)} temperature={TEMPERATURE} max_steps={MAX_STEPS}")
        # Print the hand step's finished message list.
        # Purpose: without it, the learner cannot see the request,
        # the running, and the answer going back, in that order.
        print("By hand, one tool call:")
        print(one_tool_call_by_hand())
        # Run the loop over the fixed pretend requests.
        # Purpose: without this run, the loop is only described, and
        # its stopping status stays unseen.
        status, results = run_loop(DEMO_REQUESTS)
        # Print how the loop stopped and every result it collected.
        # Purpose: without the status line, a loop that ran out of
        # steps and a loop that finished look the same on screen.
        print(f"Loop stopped as: {status}")
        for result in results:
            print(f"Tool result: {result}")
        # Finish successfully: the offline proof is complete.
        # Purpose: without this return, the program would fall
        # through into the live branch below.
        return 0

    # Live path note: real tool-calling with a live model is built
    # step by step in AAB 1.05 Parts 3-4, on this same loop. Until
    # then, the offline runs above are the runnable form of this
    # exercise - they use the real tools and the real loop, with a
    # pretend model standing where the live model will stand.
    # Purpose: without this note, a plain run would look broken when
    # it is, honestly, waiting for the lesson that wires it live.
    print("Run with --offline to walk one tool call by hand and then the loop.")
    print("Run with --endless (step 6) to watch the runaway, safely.")
    return 0


# Standard doorway: run main() only when this file is run directly.
# Purpose: without it, the check could not load this file's boxes and
# functions without the exercise running while it works.
if __name__ == "__main__":
    sys.exit(main())
