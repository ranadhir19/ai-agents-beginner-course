# Build AI Agents — The Complete Beginner Course

Companion repository for the free **Build AI Agents — The Complete Beginner Course** on
[The Architect's AI Workshop](https://www.youtube.com/@TheArchitectsAIWorkshop) (YouTube).

This course is for true beginners: no agent-building experience, and light or no Python.
It teaches agents from scratch — on raw model APIs, not inside a framework — so that when
you finish, you understand every line of the agent you built. The course is
model-agnostic: the same agent is shown running on more than one provider's models,
and frameworks appear only at the end, as an honest comparison.

## How this repo is organised

| Path | What it holds |
|---|---|
| `CURRICULUM.md` | The full course map: Phase 0 + 3 phases, 23 topics, lesson numbering (AAB P.TT) |
| `BENCHMARK.md` | The 10-dimension quality scorecard this course is measured against, with published scores |
| `thread-project/` | Penny, the household helper — the one agent the whole course builds, stage by stage |
| `exercises/` | One folder per topic: starter code, checks, and (after the attempt window) reference solutions |
| `capstones/` | Three capstones, one per phase — briefs, inputs, deliverable rubrics |
| `examples/` | Worked examples referenced by the whiteboard and coding sessions |
| `glossary.md` | Every term in the course, explained in plain language at first use |

## The format

Every topic is taught in four parts on the channel: a **learning session**, a
**whiteboard explanation**, a **coding session**, and a **tutorial + exercise**.
All code in this course follows the Beginner Code Rule: it is written incrementally
and explained line by line — what each line does, and why it is there.

## The thread project

**Penny, the household helper.** One agent, grown lesson by lesson: a one-prompt
script (Phase 1) → tools and a guarded loop → memory, a handbook she can cite,
planning, a checker partner, confirmations (Phase 2) → tests, hardening, a cost
ledger, and deployment (Phase 3). Every stage lives in `thread-project/`.

## Capstones

1. **Penny, the household helper** — instructions, three tools, a guarded loop; one request she must honestly refuse.
2. **Penny runs the household office** — memory, cited knowledge, planning, a checker; a handbook that changes mid-week.
3. **Ship your own agent** — design, build, evaluate, guard, price and deploy an agent of your own.

## Licence

MIT — see `LICENSE`. Course videos are free to watch; this repo's code and briefs
are free to use for learning. All scenarios are fictional and written for this course.
