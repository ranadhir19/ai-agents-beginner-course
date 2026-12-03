# AAB 0.04 — Your keys to the models

**Workshop Check, part 4 of 4 — the final part.** Phase 0 · Build AI Agents — The Complete Beginner Course

## What this exercise proves

When this exercise passes, your starter configuration is complete and
safe: your key lives in a private `.env` file and nowhere else, the
configuration loads it without printing it, and — when you run the live
step — the same configuration shape gets an answer from two different
free models, with one written line from you on which answered better and
why. Phase 1's first model call is this file, grown up.

## The idea, in plain language

An *API key* is a password your code shows a model company so the company
knows which account a request belongs to. (API — application programming
interface — is the name for the doorway a company opens so programs, not
just people in browsers, can ask for things.) Whoever holds your key can
spend as you and answer as you, which is why this course has one rule
that is never broken:

**Keys never go in code, never get committed, never get shared.**

A leaked key is not a theory: automated scanners sweep public code
repositories within minutes of a push, and a leaked key typically means
someone else's usage billed to you until you revoke it. The safe home for
a key is a `.env` file — a plain text file of name-equals-value lines that
lives in your project folder, is listed in the project's `.gitignore`
(the file that tells the version-control tool what never to upload), and
is read by your program at run time. This folder ships `.env.example` —
the shape, with placeholder values — because the shape is safe to share
and the values are not.

## Free tiers first — re-verified 2026-12-03

Free tiers move; the course re-verifies them at production time and dates
what it finds. Verified for this pack on **2026-12-03**:

- **Groq, Free plan — exists, no payment card needed.** Published free
  limits for the `openai/gpt-oss-120b` and `openai/gpt-oss-20b` models:
  30 requests per minute, 1,000 requests per day, 200,000 tokens per day
  (a *token* is the chunk of text, roughly three-quarters of a word, that
  models read, write and bill by). Limits are per model and per account,
  and your console shows your exact numbers — treat these figures as a
  dated snapshot, not a promise.
- **Google AI Studio, Gemini API free tier — exists, no payment card
  needed.** Free use of the Flash-class models within per-project limits
  that Google now shows inside AI Studio rather than publishing as one
  fixed table (observed free Flash allowances at re-verification were
  small — on the order of 20 requests per day per project — so check
  your own project's numbers before planning around them). The honest
  trade-off, taught in the lesson and repeated here: **on the free tier,
  Google may use your prompts to improve its products. Free tiers are for
  learning, never for secrets.**
- **Ollama — free by construction.** It runs models on your own machine:
  no key, no limits, nothing leaves the machine. The cost is your
  hardware, and small models are the honest expectation. The course
  returns to Ollama wherever a lesson benefits from it.

**Paid options, explained plainly:** when you outgrow a free tier you pay
per token — a meter, not a subscription — on Groq's Developer plan,
Gemini's paid tiers, or the OpenAI and Anthropic APIs. Nothing in this
course requires a paid tier; the meter exists so you can predict what a
month of hobby use would cost before you ever start it.

## The starter configuration — one worked shape

Every later lesson uses this same shape. A configuration names five
things: the **endpoint** (the web address your code sends requests to),
the **key** (read from `.env`, never written in code), the **model name**,
**temperature** (how adventurous the model's word choices are — 0 is
steady and repeatable, higher is more varied; the course starts at 0.2),
and the **prompt** (the words you send). `starter_config.py` in this
folder is that shape, runnable.

## Choosing a model — the decision routine

Four questions, in this order, every time you pick a model:

1. **Capability** — can it do this job at all? (A model that cannot follow
   tool instructions cannot run an agent loop, however cheap it is.)
2. **Context size** — does the whole conversation fit? Context is how
   much text the model can hold in mind at once, measured in tokens.
3. **Speed** — how fast does it answer? A loop makes many calls; a slow
   model makes a slow agent.
4. **Cost** — what does each answer cost, at the number of answers your
   project will actually make?

| Job | Free starting point | Paid upgrade when you outgrow it |
|---|---|---|
| Learning and first agents (this course) | Groq `openai/gpt-oss-20b` on the Free plan | Groq Developer plan, per-token meter |
| Long documents, big context | Gemini Flash-class model on the AI Studio free tier | Gemini paid tier, per-token meter |
| Private or offline work | A small model in Ollama, on your machine | A bigger machine, not a bill |

## The steps

1. Copy `.env.example` to a new file named `.env` in this folder. (Copy —
   the example stays untouched as the shareable shape.)
2. Get a free Groq key (console.groq.com, sign up, API Keys, create) and
   paste it as the value of `GROQ_API_KEY` in your `.env`. Get a free
   Gemini key (Google AI Studio, Get API key) and paste it as
   `GEMINI_API_KEY`. Keys are explained character by character in the
   lesson; the one thing to never do is paste a key into a `.py` file.
3. Confirm `.env` is protected: the course folder's `.gitignore` lists
   `.env`, and the check below scans this folder for anything that looks
   like a real key sitting in a shareable file.
4. Offline proof first: `python starter_config.py --offline`. It loads
   your `.env`, confirms both keys are present, and prints the
   configuration with the keys masked — present, never shown.
5. Live proof: `python starter_config.py` asks the starter question of
   your Groq model; then `python starter_config.py --provider gemini`
   asks the same question of your Gemini model.
6. Write one line in `comparison.md` (template in this folder): which
   model answered better, and why — speed, wording, or correctness, in
   your own words. One honest line is the deliverable; there is no right
   answer, only an observed one.
7. Run the check: `python check_aab_004.py`. Add `--live` only if you
   also want the check to make the two live calls itself.

## `starter_config.py`, explained section by section

The full line-by-line table is in the lesson; the pack summary:

- The `import` lines bring in only tools Python already owns (`os` for
  environment values, `json` and `urllib` for the web call, `argparse`
  for the `--provider` / `--offline` switches). No library is needed for
  a raw model call — that is the point of showing it raw first.
- `load_env()` reads the `.env` file beside the script, line by line,
  keeping only `NAME=value` lines, and stores them where `os.environ`
  keeps such values. Without it, the key would have to live in the code —
  the one thing the rule forbids.
- `CONFIG` names the two providers as data: endpoint, key name, model.
  Adding a provider later is adding a block of data, not rewriting the
  program — the shape is the lesson.
- `ask()` builds the request exactly as the provider's doorway expects:
  the model name, the prompt, the temperature, and the key carried in a
  header (a label attached to the request, not in its body and never in
  its address). It returns only the answer text.
- The doorway block at the bottom reads your switches, loads the `.env`,
  refuses to run live without the needed key (naming the fix), and in
  `--offline` mode prints the masked configuration instead of calling.

## Check your work

`python check_aab_004.py` verifies, without making any live call: the
`.env` file exists, both key names are present in it, no file in this
folder that is safe to share contains anything shaped like a real key,
`starter_config.py --offline` runs and masks both keys, and
`comparison.md` holds your one-line verdict. The live calls stay yours to
make in step 5 — a check that spends your free allowance without asking
would break the course's own manners.

## Done when

- [ ] `.env` exists in this folder with both free keys, and appears in no commit.
- [ ] `starter_config.py --offline` prints the masked configuration.
- [ ] Both live calls answered the starter question.
- [ ] `comparison.md` holds your one line on which answered better, and why.
- [ ] `check_aab_004.py` prints PASS — **Workshop Check complete.**
