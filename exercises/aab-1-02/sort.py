#!/usr/bin/env python3
"""AAB 1.02 exercise starter: sort eight everyday programs.

Every line of this file is explained in the comment above it, under the
course's Beginner Code Rule: what the line does, and why it is there.
Your job (README, steps 1-3): in the ANSWERS box, give each program
one of the three labels - chatbot, script, or agent - and in the
REASONS box, defend each call in one line of your own words.
"""

# The eight everyday programs to sort. Each entry is a pair: a short
# name, then a plain description of what the program does. These are
# given, not yours to edit - the sorting below is the exercise. Every
# program is fictional, invented for this course.
PROGRAMS = [
    ("1", "Help-desk answerer: you type a question, a model writes an answer in words, and that is all it ever does - it takes no action and uses no tools."),
    ("2", "Nightly backup copier: at the same time every night it copies the same folder to the same backup place, in the same fixed steps, with no model involved."),
    ("3", "House helper: it hears a request, decides whether it needs the clock tool or the calculator tool, runs the one it chose, looks at the result, and decides whether it is finished or needs another step."),
    ("4", "Recipe converter: you type a quantity, and it converts it with the same fixed arithmetic every time - no model, no choices, the same steps for every input."),
    ("5", "Story teller: you give it a starting idea, a model invents a short story in words, and it does nothing else - no tools, no actions, no next step to decide."),
    ("6", "Trip planner helper: given a trip goal, it decides what to check first, checks the calendar and the weather through tools, reads what came back, and decides what to check next before it answers."),
    ("7", "Photo sorter: it moves each photo into a folder named for the year on the photo's date stamp, following the same fixed rule for every photo, with no model involved."),
    ("8", "Repair troubleshooter: it asks about a symptom, decides which test to run next, runs it, reads the result, and keeps deciding the next test until it can name the fault."),
]

# YOUR SORTING goes in this box. Replace each placeholder with exactly
# one label: chatbot, script, or agent. The three labels, in plain
# words: a chatbot answers in words and does nothing else; a script
# follows fixed orders in the same steps every time; an agent decides
# its next step as it goes, using tools and looking at results.
# Without your labels here, the check has nothing of yours to judge.
ANSWERS = {
    "1": "REPLACE-WITH-LABEL",
    "2": "REPLACE-WITH-LABEL",
    "3": "REPLACE-WITH-LABEL",
    "4": "REPLACE-WITH-LABEL",
    "5": "REPLACE-WITH-LABEL",
    "6": "REPLACE-WITH-LABEL",
    "7": "REPLACE-WITH-LABEL",
    "8": "REPLACE-WITH-LABEL",
}

# YOUR REASONS go in this box. Replace each placeholder with one line
# in your own words that defends that program's label - name the fact
# in its description that decided you. A label with no defence is a
# guess; the defence is where the learning in this exercise lives.
REASONS = {
    "1": "REPLACE-WITH-REASON",
    "2": "REPLACE-WITH-REASON",
    "3": "REPLACE-WITH-REASON",
    "4": "REPLACE-WITH-REASON",
    "5": "REPLACE-WITH-REASON",
    "6": "REPLACE-WITH-REASON",
    "7": "REPLACE-WITH-REASON",
    "8": "REPLACE-WITH-REASON",
}


# This doorway runs the printing below only when this file is run
# directly, so the check can read the boxes above without the table
# printing while it works.
if __name__ == "__main__":
    # Print a heading, so the table below is labelled when it appears.
    print("My sorting for AAB 1.02:")
    # A loop takes each program in order, one at a time, so the print
    # lines are written once instead of eight times by hand.
    for number, description in PROGRAMS:
        # Print this program's number, the label you gave it, and
        # your one-line defence of that label, on one line.
        print(number + ". " + ANSWERS[number] + " - " + REASONS[number])
