# Glossary — every term, in plain language

The course rule: a term is explained in everyday words the first time it is
used, and only then named. This glossary collects those first explanations.
It grows as lessons publish.

- **Agent** — a program that uses a model to decide its next step: it has instructions, tools it can ask to use, and a loop that keeps it going until the job is done or it stops on purpose.
- **API** — a way for one program to ask another program (here, a model company's service) to do something, by sending it a structured message.
- **API key** — a password your code shows the model company so it knows the request is yours. Never shared, never written into code, never committed.
- **Context window** — how much text a model can consider at once, measured in tokens. If it does not fit, the model cannot see it.
- **Embedding** — turning a piece of text into a list of numbers that captures its meaning closely enough that similar meanings land near each other, so a program can search by meaning.
- **Environment (virtual environment, venv)** — a separate toolbox of libraries kept per project, so one project's tools cannot break another's.
- **Hallucination** — the course says "the model invents": a confident answer that is not true. Named here because the rest of the world uses the word.
- **Loop** — the repeating cycle of an agent: look at what it has, decide the next step, act, look again.
- **Model** — the AI system (from a provider, or running locally) that reads messages and writes replies, and can ask for tools.
- **Prompt** — the instructions and messages sent to a model. In this course: prompts are instructions, written to be followed.
- **Regression check** — re-running the same test set after a change, to catch anything the change broke.
- **Temperature** — a setting for how adventurous a model's answers are: low is steady and repeatable, high is varied and surprising.
- **Token** — the small piece of text (roughly three-quarters of a word, on average) that models read, write, count and charge by.
- **Tool** — a function the model may ask the program to run (check the time, do arithmetic, read a file), whose result is handed back to the model.
- **Trace** — the written record of what an agent actually did, step by step. The first thing you read when something goes wrong.
