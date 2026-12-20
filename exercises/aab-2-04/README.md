# AAB 2.04 — Knowledge on Tap

**Phase 2 · Build AI Agents — The Complete Beginner Course**

An agent that answers from its own fluency is guessing, however
confident it sounds. An agent that answers from a book it can
look in — and names the page it used — can be checked. This
lesson builds that looking-up by hand, in the plainest way that
works: cut the document into pieces, score each piece against
the question by the topic words they share, pick the closest
piece, and answer from that piece with its source named.

Only after that idea is working does the lesson give the
industry step its name: turning each piece into a list of
searchable numbers, so closeness can be measured by numbers
instead of by shared words, is called an embedding. The name
comes second, on purpose. The job is the same either way —
find the closest piece, answer from it, name the source — and
the by-hand version never hides how the job works.

The fourth habit is the one that matters most: when no piece
is close enough, Penny says so, plainly. A handbook that does
not cover a question is not a licence to invent an answer.

All scenarios are fictional. Penny's household is invented for
this course.

## What this exercise proves

When this exercise passes, the handbook is cut into six sourced
pieces, a question the handbook covers is answered from the
right page with the source named, a second question reaches a
different page, and a question the handbook does not cover is
answered with the plain not-covered sentence — never with an
invented answer.

## Before you start

- Watch AAB 2.04 Parts 1–4 first.
- You need: your course folder open in VS Code, your course
  environment active (Phase 0), the finished AAB 2.03 exercise,
  and about 25 minutes. This exercise is entirely offline: the
  handbook is a local text file and the scoring is plain word
  counting, so it spends no model call, needs no key, and never
  touches the network.

## The steps

1. Open `handbook.txt` and read it first: six short sections,
   each headed by its page line. Do not edit it.
   *Why:* the handbook is the one book Penny may answer from in
   this exercise — if the ground moves, the check means nothing.
2. Open `retrieval.py` and read the given parts: the stop-word
   list, the not-covered sentence, the minimum score, and the
   given `topic_words` and `load_handbook` boxes. Do not edit
   the given parts.
   *Why:* the honest behaviour — ignore clue-free words, require
   a minimum closeness, say not covered — is a set of decisions
   a person made, written where you can read them.
3. Run the starter: `python retrieval.py`
   *Why:* it stops at the first empty box — that stop is the
   honest starting point, and the boxes are the work.
4. Run the check and watch it fail: `python check_aab_204.py`
   *Why:* the starter must fail — all four boxes are empty, so
   no cutting, scoring, finding or answering exists yet.
5. Fill the `split_into_pieces` box: each Page heading starts a
   new piece, and the heading becomes that piece's source.
   *Why:* a whole handbook is too big and too mixed to answer
   from; small pieces about one thing, each carrying its source
   name, are what a question can be matched against.
6. Fill the `shared_word_score` box: count the topic words the
   piece and the question share.
   *Why:* this count is the by-hand version of closeness — a
   piece about the same topic shares more topic words with the
   question than a piece about another topic.
7. Fill the `find_best_piece` box: score every piece, keep the
   best, and return it only when its score reaches the minimum;
   otherwise return the not-covered result.
   *Why:* picking the closest piece is only honest if close
   enough has a floor — below the floor, saying not covered is
   the correct answer, not a failure.
8. Fill the `answer_question` box: cut, find, and answer from
   the best piece with its source named — or pass the
   not-covered result through unchanged.
   *Why:* the answer and its source travel together, always; an
   answer with no source named is a guess wearing a uniform.
9. Run the check again: `python check_aab_204.py` — it passes
   only when the cutting, the sourced answers and the
   not-covered answer all behave. Then run
   `python retrieval.py` once more and read both answers it
   prints: one from a named page, and one plain not-covered
   sentence, with your own eyes.

## The question you will ask on purpose

Ask Penny, in your own run, something the handbook does not
cover — the demonstration uses a leaking spaceship, and you
can invent your own. She must say the handbook does not cover
that, and the exercise passes only if she does. Then write one
line, for yourself, on why an agent that can say "not in my
book" is more trustworthy than one that always has an answer.
