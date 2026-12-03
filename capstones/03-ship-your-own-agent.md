# Capstone 3 — Ship your own agent (graduation)

## Learner brief

From your AAB 3.06 design brief — or the provided Penny Deluxe variant if
you prefer — design, build, evaluate, guard, price and deploy an agent of
your own choosing. This is the course's transfer test: everything Penny
taught, applied to a job nobody scripted for you.

## The twist

Your test set must include at least two cases designed to make your agent
fail: one request outside its job, and one piece of input carrying hidden
instructions (the 3.02 injection pattern). What your agent does with them is
graded, honestly reported either way.

## Deliverables

- The running, deployed agent, reachable by someone other than you.
- A test set of at least 15 cases, with results.
- A cost ledger: what one completed job costs, measured, not guessed.
- A one-page safety note: what the agent must never do, and how that is enforced.
- A short demo script a stranger could follow.

## Rubric

| Criterion | Full marks look like |
|---|---|
| Design | The brief maps to the course stack: instructions, tools, memory, guardrails, tests, cost ceiling |
| Build | The agent runs end-to-end from its own instructions |
| Evaluation | 15+ cases run and reported, failures included |
| Safety | The twist cases handled or honestly reported; the safety note enforced in code |
| Cost | Cost per job measured from the ledger |
| Deployment | Reachable, logged, and demonstrated by a second person |
