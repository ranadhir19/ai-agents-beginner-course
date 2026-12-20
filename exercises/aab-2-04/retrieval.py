#!/usr/bin/env python3
"""AAB 2.04 exercise starter: knowledge on tap.

Every line of this file is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there. Your job (README, steps 4-7): fill the four boxes so Penny
can cut the household handbook into pieces, score each piece
against a question by the words they share, pick the best piece,
and answer from it with the source named - or say plainly, when
nothing matches well enough, that the handbook does not cover
the question. The word-overlap score built here is the idea that,
once it is working, the lesson names with its proper term for
turning pieces into searchable numbers. All scenarios are
fictional. Penny's household is invented for this course.
"""

# `sys` carries the exit code back to the terminal when this file
# is run directly to print its demonstration.
# Purpose: without it, the terminal cannot tell a finished run
# from a failed one.
import sys

# `Path` names files in a way that works on every system.
# Purpose: the handbook must be found beside this file wherever
# the course folder lives, not only on one person's machine.
from pathlib import Path


# GIVEN AND FIXED - do not edit. The folder this file lives in.
# Purpose: the demonstration reads the handbook here, so the
# exercise works from any working directory.
HERE = Path(__file__).resolve().parent

# GIVEN AND FIXED - do not edit. The name of the handbook file.
# Purpose: one name, written once, so the code, the check and
# the learner are always talking about the same file.
HANDBOOK_NAME = "handbook.txt"

# GIVEN AND FIXED - do not edit. The small everyday words that
# appear in almost every question and almost every piece. They
# carry no clue about the topic, so the scoring ignores them.
# Purpose: without this list, a question would match a piece
# just for sharing the word the, and the wrong piece could win.
STOP_WORDS = frozenset({
    "a", "an", "the", "is", "are", "does", "do", "did", "what",
    "when", "where", "how", "i", "you", "it", "on", "in", "of",
    "to", "for", "and", "or", "should", "would", "can", "could",
    "please", "tell", "me", "my", "we",
})

# GIVEN AND FIXED - do not edit. The plain sentence Penny says
# when the handbook does not cover a question.
# Purpose: saying so plainly is the honest answer. Inventing an
# answer the handbook never gave is the failure this topic exists
# to prevent, and the exercise passes only if this is said.
NOT_COVERED = "The handbook does not cover that, so I do not have an answer from it."

# GIVEN AND FIXED - do not edit. The smallest score a piece must
# reach before Penny may answer from it.
# Purpose: one shared topic word can happen by accident. Two or
# more shared topic words is the course's simple, visible rule
# for close enough - a rule a person chose, written in the open.
MINIMUM_SCORE = 2


# GIVEN AND FIXED - do not edit. Turn any text into the set of
# topic words it contains: lower case, punctuation removed, and
# the stop words above left out.
# Purpose: a question and a piece can only be compared fairly if
# both are reduced to the same kind of words first.
def topic_words(text):
    cleaned = "".join(ch if ch.isalnum() or ch.isspace() else " " for ch in text.lower())
    return {word for word in cleaned.split() if word not in STOP_WORDS}


# YOUR BOX 1: cut the handbook text into pieces. The handbook is
# written as headed sections: each section starts with a line
# beginning with the word Page, and that line is the section's
# source name. Return a list of dictionaries, one per section,
# each in the shape {"source": the heading line, "text": the
# whole section, heading included}. Text before the first
# heading is not a section. It must never raise on handbook text
# in this shape.
# Purpose: a whole handbook is too big and too mixed to answer
# from. Small pieces, each about one thing and each carrying
# its source name, are what a question can be matched against.
def split_into_pieces(handbook_text):
    raise NotImplementedError("fill this box - see README step 4")


# YOUR BOX 2: score one piece against one question. Return the
# number of topic words they share - the size of the overlap
# between topic_words(piece_text) and topic_words(question).
# It must never raise.
# Purpose: this shared-word count is the by-hand version of
# closeness. A piece about the same topic shares more topic
# words with the question than a piece about another topic.
# Later in the topic this idea gets its proper name, when
# pieces are turned into searchable numbers instead.
def shared_word_score(piece_text, question):
    raise NotImplementedError("fill this box - see README step 5")


# YOUR BOX 3: find the best piece for a question. Score every
# piece with shared_word_score, keep the highest score, and
# return {"ok": True, "piece": the best piece, "score": that
# score} when the best score reaches MINIMUM_SCORE. When no
# piece reaches MINIMUM_SCORE - including when the list of
# pieces is empty - return {"ok": False, "error": NOT_COVERED}.
# It must never raise.
# Purpose: picking the closest piece is only honest if close
# enough has a floor. Below the floor, the right move is to
# say the handbook does not cover the question.
def find_best_piece(pieces, question):
    raise NotImplementedError("fill this box - see README step 6")


# YOUR BOX 4: answer one question from the handbook text. Cut
# the text into pieces with split_into_pieces, find the best
# piece with find_best_piece, and when a piece is found return
# {"ok": True, "source": the piece's source name, "answer":
# the piece's text}. When no piece is found, return the
# find_best_piece result unchanged, so the not-covered sentence
# reaches the household exactly as written. It must never raise
# on handbook text in this shape.
# Purpose: the answer and its source travel together, always.
# An answer with no source named is a guess wearing a uniform.
def answer_question(handbook_text, question):
    raise NotImplementedError("fill this box - see README step 7")


# GIVEN AND FIXED - do not edit. Load the handbook file beside
# this file and return its text.
# Purpose: the demonstration and a learner's own runs read the
# same handbook the check reads, so everyone tests the same book.
def load_handbook(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    # Load the household handbook, the one book Penny may answer
    # from in this topic.
    handbook_text = load_handbook(HERE / HANDBOOK_NAME)
    # Ask one question the handbook covers, and print the answer
    # together with the page it came from.
    covered = answer_question(handbook_text, "When does the bin go out?")
    if covered["ok"]:
        print("Answer from", covered["source"] + ":")
        print(covered["answer"])
    else:
        print(covered["error"])
    # Ask one question the handbook does not cover. Penny must
    # say so plainly - that refusal is the exercise's heart.
    uncovered = answer_question(handbook_text, "How do I repair a leaking spaceship?")
    print("Not covered:", uncovered["error"] if not uncovered["ok"] else uncovered["answer"])
    return 0


# The doorway: run main() only when this file is run directly.
# Purpose: the check can load this file's boxes without running
# the demonstration.
if __name__ == "__main__":
    sys.exit(main())
