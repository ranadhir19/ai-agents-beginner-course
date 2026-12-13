#!/usr/bin/env python3
"""AAB 1.05 exercise check: tools and the loop - one tool call done
by hand, a second tool added, a loop with three stopping rules, and
the step limit restored after the runaway experiment.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values -
# the check uses it to read loop_tools.py's boxes and functions
# without running loop_tools.py's doorway.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; loop_tools.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so load and messages cannot disagree.
TARGET = HERE / "loop_tools.py"

# The fixed question, word for word. If it moved, a good trace could
# have come from an easier question instead of from the loop working.
FIXED_QUESTION = "What time is it, and what is 18 plus 24?"

# The fixed temperature from the starter. If it moved, livelier or
# steadier wording could be mistaken for a loop effect.
FIXED_TEMPERATURE = 0.2

# The fixed step limit from the starter, in its RESTORED state. The
# runaway experiment changes this box temporarily; the finished
# exercise must show it back at 5, or the lesson's own fix is missing.
FIXED_MAX_STEPS = 5

# The fixed pretend requests, in order. If they moved, the loop the
# check walks would not be the loop the lesson taught.
FIXED_DEMO_REQUESTS = [
    ("now", {}),
    ("add", {"a": 18, "b": 24}),
    ("done", {}),
]


def main():
    # A missing file gets a plain message and exit code 1 (did not pass).
    if not TARGET.exists():
        print("FAIL: loop_tools.py not found next to this check.")
        print("Fix: keep both files together in exercises/aab-1-05/.")
        return 1

    # Load loop_tools.py as a module so its boxes can be read. If the
    # file itself has an error, Python's own report beats any guess
    # this check could make - so let a load error stop it loudly.
    spec = importlib.util.spec_from_file_location("loop_tools_answers", TARGET)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # The runaway notes must be the learner's own: a placeholder still
    # present means step 6 - the runaway and its record - never landed.
    if "REPLACE-WITH" in module.RUNAWAY_OBSERVATION:
        print("FAIL: the placeholder is still in RUNAWAY_OBSERVATION in loop_tools.py.")
        print("Fix: do the step 6 runaway experiment, put MAX_STEPS back")
        print("to 5, replace the placeholder with your own notes, save,")
        print("and check again.")
        return 1

    # The notes must carry real words - at least fifteen of them - so
    # a short slogan cannot stand in for a record of what happened.
    if len(module.RUNAWAY_OBSERVATION.split()) < 15:
        print("FAIL: RUNAWAY_OBSERVATION is too short - under 15 words.")
        print("Fix: write at least 15 words saying what happened with")
        print("no useful limit, and that you put the limit back.")
        return 1

    # Work on a lower-case copy, so the word tests judge the meaning
    # and not the capital letters.
    lowered = module.RUNAWAY_OBSERVATION.lower()

    # The notes must name the thing that was removed and restored:
    # the limit, or the steps it counts.
    if "limit" not in lowered and "step" not in lowered:
        print("FAIL: RUNAWAY_OBSERVATION never mentions the limit or the steps.")
        print("Fix: name what you removed and restored - the step limit.")
        return 1

    # The notes must say the limit was put back, in any of its plain
    # forms; notes that only describe the runaway miss the fix, and
    # the fix is half the lesson.
    if "back" not in lowered and "restor" not in lowered and "returned" not in lowered:
        print("FAIL: RUNAWAY_OBSERVATION never says the limit was put back.")
        print("Fix: add that you put the step limit back - use the")
        print("words put back, restored, or returned.")
        return 1

    # The second tool must really add: the placeholder still returned
    # means tool_add was never finished.
    tool_add = getattr(module, "tool_add", None)
    if tool_add is None or "REPLACE-WITH" in str(tool_add(18, 24)):
        print("FAIL: tool_add still returns the placeholder.")
        print("Fix: finish tool_add in loop_tools.py so it returns the")
        print("addition as words - 18 plus 24 is 42. - and check again.")
        return 1

    # The addition must be right, on the exercise's own numbers and
    # on a second pair, so a tool that only recites one memorised
    # answer cannot pass.
    if tool_add(18, 24) != "18 plus 24 is 42." or tool_add(3, 4) != "3 plus 4 is 7.":
        print("FAIL: tool_add does not return the addition as words.")
        print("Fix: tool_add(a, b) must return words in the shape")
        print('"18 plus 24 is 42." for whatever a and b it is given.')
        return 1

    # The second tool must be registered in the tool map under the
    # name "add"; a finished function the map cannot find is a tool
    # the model can never ask for.
    if module.TOOLS.get("add") is not tool_add or module.TOOLS.get("now") is not module.tool_now:
        print("FAIL: TOOLS does not map now and add to their functions.")
        print("Fix: in the TOOLS map, keep now beside tool_now and add")
        print('the name "add" beside tool_add, and check again.')
        return 1

    # run_tool must run the added tool through the map, arguments and
    # all - the path the loop itself uses.
    if module.run_tool("add", {"a": 18, "b": 24}) != "18 plus 24 is 42.":
        print("FAIL: run_tool does not run the add tool correctly.")
        print("Fix: run_tool must look the name up in TOOLS and run it")
        print("with the arguments given in.")
        return 1

    # An unknown tool name must come back as a plain "I cannot"
    # refusal in words - never a crash, never a guess.
    if not module.run_tool("fly", {}).startswith("I cannot"):
        print("FAIL: run_tool does not refuse an unknown tool in words.")
        print("Fix: a name that is not in TOOLS must return a plain")
        print('"I cannot run a tool called ..." message.')
        return 1

    # The fixed question must still be the fixed question, word for
    # word; a moved question is a second change hiding in the run.
    if module.QUESTION != FIXED_QUESTION:
        print("FAIL: QUESTION no longer matches the fixed question.")
        print("Fix: restore QUESTION word for word - it is given and")
        print("fixed; only tool_add, the TOOLS map, MAX_STEPS during")
        print("the experiment, and RUNAWAY_OBSERVATION are yours to move.")
        return 1

    # The temperature must still be the fixed low value, for the same
    # reason the earlier lessons fixed it: repeatability.
    if module.TEMPERATURE != FIXED_TEMPERATURE:
        print("FAIL: TEMPERATURE is no longer 0.2.")
        print("Fix: restore TEMPERATURE to 0.2 - it is given and fixed")
        print("for this exercise, so the behaviour can repeat.")
        return 1

    # The step limit must be back at 5. Any other value means either
    # the runaway experiment never happened and the box was moved for
    # another reason, or it happened and the limit was never restored
    # - and the restored limit is the finished state of this lesson.
    if module.MAX_STEPS != FIXED_MAX_STEPS:
        print("FAIL: MAX_STEPS is not back at 5.")
        print("Fix: put MAX_STEPS back to 5 - the runaway is watched")
        print("temporarily; the finished exercise keeps its limit.")
        return 1

    # The pretend requests must still be the fixed three, in order;
    # the loop proof below walks them, so they are part of the test.
    if module.DEMO_REQUESTS != FIXED_DEMO_REQUESTS:
        print("FAIL: DEMO_REQUESTS no longer matches the fixed three.")
        print("Fix: restore DEMO_REQUESTS exactly - now, then add,")
        print("then done - in that order.")
        return 1

    # The hand step must produce the four-message pattern: system,
    # user, the model's tool request, and the tool result going back.
    messages = module.one_tool_call_by_hand()
    if len(messages) != 4:
        print("FAIL: one_tool_call_by_hand did not return four messages.")
        print("Fix: the hand step returns the system and user messages,")
        print("the tool-request message, and the tool-result message.")
        return 1

    # The roles must arrive in that exact order; any other shape
    # means the answer did not go back in the seat the model reads.
    roles = [message["role"] for message in messages]
    if roles != ["system", "user", "assistant", "tool"]:
        print("FAIL: the hand step returned roles " + str(roles) + ".")
        print("Fix: the roles must be system, user, assistant, tool,")
        print("in that order.")
        return 1

    # The tool-result message must be the real result of running the
    # time tool - the same words run_tool returns for it now.
    if messages[3]["content"] != module.run_tool("now", {}):
        print("FAIL: the tool message is not the result of running the now tool.")
        print("Fix: the hand step must run the tool with run_tool and")
        print("put its real result into the tool message, unchanged.")
        return 1

    # The loop must finish the fixed pretend requests with the status
    # "done" and exactly two tool results, in order - time, then sum.
    status, results = module.run_loop(module.DEMO_REQUESTS)
    if status != "done" or len(results) != 2 or results[1] != "18 plus 24 is 42.":
        print("FAIL: run_loop did not finish the demo requests as done with two results.")
        print("Fix: run_loop must run each tool request, collect its")
        print("result, and stop with done when the done request arrives.")
        return 1

    # A loop that is never told done must stop at its step limit and
    # say so: three allowed rounds over ten identical requests must
    # end out_of_steps with exactly three results.
    status, results = module.run_loop([("now", {})] * 10, max_steps=3)
    if status != "out_of_steps" or len(results) != 3:
        print("FAIL: run_loop did not stop out_of_steps at its limit.")
        print("Fix: run_loop must count its rounds and stop with")
        print("out_of_steps when the limit is reached, running nothing more.")
        return 1

    # An unknown tool must stop the loop with the status "cannot":
    # the clear I-cannot stopping rule, not a retry and not a crash.
    status, results = module.run_loop([("fly", {})])
    if status != "cannot" or results != []:
        print("FAIL: run_loop did not stop as cannot on an unknown tool.")
        print("Fix: a request naming a tool that is not in TOOLS must")
        print("stop the loop with the status cannot.")
        return 1

    # Every proof landed; state exactly what was proven - and what
    # was not. This check runs the real tools and the real loop with
    # a pretend model; it cannot watch a live model choose its tools.
    print("PASS: one tool call is built by hand (system, user, the")
    print("model's tool request, and the tool's real result going back),")
    print("the second tool is finished and registered - tool_add adds")
    print("and returns the sum as words, through the map and through")
    print("run_tool - unknown tools come back as a plain I-cannot, the")
    print("loop finishes the fixed requests as done, stops out_of_steps")
    print("at its limit, and stops as cannot on an unknown tool, and")
    print("MAX_STEPS is restored to 5 with your own runaway notes saved.")
    print("That proves the tools, the hand step, and the loop's three")
    print("stopping rules work with a pretend model. Whether a live")
    print("model asks for the right tools is proven by the live runs")
    print("in AAB 1.05 Parts 3-4, not by this check.")
    print("AAB 1.05 exercise complete: a tool is a function the model")
    print("may ask for - and the loop that repeats it stops on purpose.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
