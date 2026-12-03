# Penny v0 — AAB 1.03 Talking to a model

Penny's first stage: a one-prompt script that answers one question about
the house. She has no tools, no memory and no loop yet — deliberately.
This stage proves one thing only: your code can send a message to a
model and print the reply. Everything later is built on this shape.

All scenarios are fictional. Penny's household is invented for this course.

## Run it

1. Copy your `.env` file from the AAB 0.04 exercise into this folder
   (it holds your free keys; it is never committed).
2. In a terminal in this folder: `python penny.py`
3. Offline proof, with no call and no key needed: `python penny.py --offline`

## What each line does — and why it is there

The Beginner Code Rule applies to this file exactly as it does on screen:
every line of `penny.py` is explained here, and in the comments above it.

| Line or block | What it does, in plain language | Purpose — why it is there / what breaks without it |
|---|---|---|
| `import argparse` | Lets the script read switches typed after its name, such as `--offline` | Without it, proving the setup works would cost a real model call every time |
| `import json` | Turns Python values into the text format web services expect, and back | Without it, the script cannot build the message the model doorway accepts |
| `import os` | Reads values from the environment shelf, where the `.env` values are placed | Without it, the key would have to be written in the code — the one rule this course never breaks |
| `import sys` | Stops the program cleanly with a clear message when a key is missing | Without it, a missing key becomes a confusing crash halfway through a call |
| `import urllib.request` | Sends a web request using only Python's built-in tools | Without it, a learner would need a library before seeing that a model call is just a web request — nothing here is magic |
| `from pathlib import Path` | Names files the same way on Windows, Mac and Linux | Without it, finding the `.env` file beside the script would differ per computer |
| `HERE = Path(__file__).resolve().parent` | Works out the folder this script lives in | Without it, the script only finds `.env` when run from one exact folder |
| `ENDPOINT / KEY_NAME / MODEL` | The starter configuration from AAB 0.04: where to send, which key name to read, which free model to ask | Without this one shape, every later lesson would invent its own configuration and nothing would carry forward |
| `INSTRUCTIONS = "You are Penny..."` | The system message: who Penny is and what she answers about | Without instructions, the model answers as a general chatbot, not as the household helper |
| `QUESTION = "Where do we keep..."` | The one user question this stage asks | Without a fixed first question, a beginner cannot tell whether a different answer came from their change or from a different question |
| `load_env()` | Reads `NAME=value` lines from `.env`, skipping blank lines and notes | Without it, keys in `.env` never reach the program |
| `mask()` | Shows only the first 3 and last 2 characters of a key | Without it, proving a key is loaded would mean printing the key — a leak |
| `ask_penny()` — body build | Builds the message list: the system message first, then the user question | Without both roles, Penny has neither her job description nor her task |
| `ask_penny()` — temperature 0.2 | Sets how adventurous the word choices are, low and steady | Without naming it, a beginner cannot explain why the same question can answer differently twice |
| `ask_penny()` — request build | Packs the body as JSON bytes and attaches the key in the Authorization header | Without the header, the doorway refuses the call; without JSON, it cannot read the body |
| `ask_penny()` — send and read | Sends with a 60-second limit and reads the answer's words out of the reply shape | Without the limit, a stuck call hangs forever; without the reply path, the script prints raw data instead of Penny's answer |
| `main()` — `--offline` branch | Prints the configuration with the key masked and calls nothing | Without it, there is no safe, free way to check the setup before spending a call |
| `main()` — live branch | Asks Penny the question and prints her answer under her name | Without it, the script would load everything and show nothing |
| `if __name__ == "__main__":` | Runs `main()` only when this file is run directly | Without it, importing this file in a later stage would trigger a call by accident |

## Try it

Change only the `QUESTION` line and run again. Then change only the
`INSTRUCTIONS` line. Notice which change moves the answer more — that
observation is the whole of AAB 1.04, arriving early.
