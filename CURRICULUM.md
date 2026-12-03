# Curriculum — Build AI Agents — The Complete Beginner Course

Lesson numbering: AAB P.TT (phase.topic). Every topic is taught in four parts:
(1) learning session, (2) whiteboard explanation, (3) coding session,
(4) tutorial + exercise. The thread project throughout is **Penny, the
household helper** (see `thread-project/`).

## Phase 0 — Set Up Your Workshop

- **AAB 0.01 Meet your workshop: VS Code from zero** — install, open a project folder, the file tree, edit/save/run, the integrated terminal, the Python extension, the few settings that matter.
- **AAB 0.02 The terminal and Python** — what a terminal is, the five commands the course uses, installing Python and proving it works, project folder structure.
- **AAB 0.03 One project, one environment** — virtual environments in plain language, pip, and the starter libraries (requests/httpx, python-dotenv, provider SDKs).
- **AAB 0.04 Your keys to the models** — API keys and .env hygiene, free tiers first (Groq, Google AI Studio / Gemini, Ollama), paid options explained, one worked starter configuration, and the model-choice routine.

## Phase 1 — Your First Agents

- **AAB 1.01 Python, gently** — only the Python this course uses, in the order it uses it.
- **AAB 1.02 What an agent actually is** — model + instructions + tools + loop; chatbot vs script vs agent.
- **AAB 1.03 Talking to a model** — the first API call; messages, roles, temperature. Penny v0.
- **AAB 1.04 Prompts are instructions** — instructions a model can follow; examples; repeatable behaviour. Penny v0.1.
- **AAB 1.05 Tools and the loop** — a tool call by hand, then the loop, then the stopping rules. Penny v1.
- **AAB 1.06 When agents go wrong** — invented answers, wrong tools, runaway loops; reading the trace.

**Capstone 1 — Penny, the household helper** (see `capstones/`).

## Phase 2 — Agents That Actually Work

- **AAB 2.01 Tools done properly** — tool definitions, structured arguments, errors returned as data.
- **AAB 2.02 Files, APIs and the real world** — reading files, calling a public API, surviving failure.
- **AAB 2.03 Memory** — conversation memory, summaries, long-term memory in a file.
- **AAB 2.04 Knowledge on tap** — retrieval for agents, built by hand; answers with the source named.
- **AAB 2.05 Planning** — plan-then-act, checklists, re-planning when a step fails.
- **AAB 2.06 More than one agent** — a doer and a checker; when one agent is enough.
- **AAB 2.07 Guardrails and asking for help** — confirmations, permission lists, the human in the loop.

**Capstone 2 — Penny runs the household office** (see `capstones/`).

## Phase 3 — Agents in the Real World

- **AAB 3.01 How do you know it is good?** — a small test set, scoring by hand, re-running after changes.
- **AAB 3.02 Safety, honestly** — prompt injection in plain words, data leakage, what never to give an agent.
- **AAB 3.03 What it costs** — tokens, price pages, caching, model size, cost per task. Penny's cost ledger.
- **AAB 3.04 Frameworks, honestly** — one feature rebuilt in a framework; from-scratch vs framework decision rules.
- **AAB 3.05 Putting your agent where people can use it** — deployment at beginner scale, keys in production, the first week of care.
- **AAB 3.06 Your agent, your rules** — the graduation design lesson; the map of where to go next.

**Capstone 3 — Ship your own agent** (see `capstones/`).
