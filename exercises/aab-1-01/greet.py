#!/usr/bin/env python3
"""AAB 1.01 exercise starter: ask a name, greet it three different ways.

Every line of this file is explained in the comment above it, under the
course's Beginner Code Rule: what the line does, and why it is there.
Your job (README, steps 1-3): replace the three placeholder greetings
with three greetings of your own, save, and run the file.
"""

# A function is a named set of steps you can reuse. This one builds one
# greeting sentence out of two pieces: the greeting words and the name.
# Without a function, the joining step would be copied three times, and
# a fix to the joining would have to be made in three places.
def make_greeting(words, name):
    # Join the pieces into one sentence: the greeting words, a space,
    # the name, and an exclamation mark. `return` hands that sentence
    # back to whichever line asked for it.
    return words + " " + name + "!"


# `input` prints its words as a question and waits for the person to
# type an answer; the answer is stored in the variable `name`. A
# variable is a named box that holds a value — without it, the typed
# name would vanish the moment it was typed.
name = input("What is your name? ")

# A decision: `if` runs the lines under it only when its test is true.
# Here the test asks whether the typed name is empty (nothing typed).
# Without this guard, an empty name would produce three greetings
# addressed to nobody, with no hint about what went wrong.
if name == "":
    # Tell the person plainly what happened and what to do instead.
    print("No name was typed. Run me again and type a name.")
else:
    # A list holds several values in one named box, in order. This list
    # holds the three greeting wordings. The three placeholders are
    # yours to replace — that replacement is the exercise.
    greetings = [
        "REPLACE-WITH-GREETING-1",
        "REPLACE-WITH-GREETING-2",
        "REPLACE-WITH-GREETING-3",
    ]

    # A loop repeats steps once per item. `for` takes each greeting in
    # the list, one at a time, and runs the line under it with that
    # greeting in the variable `words`. Without the loop, the print
    # line would be written out three times by hand.
    for words in greetings:
        # Build this greeting with the function above and print it.
        print(make_greeting(words, name))

    # `len` counts the items in the list; `str` turns that number into
    # words so it can join the sentence. This line proves the count
    # came from the list itself, not from a number typed by hand.
    print("That was " + str(len(greetings)) + " different greetings.")
