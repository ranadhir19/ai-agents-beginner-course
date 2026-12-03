#!/usr/bin/env python3
"""Workshop Check, part 4 (final): the starter configuration is safe and
complete. Makes NO live model calls — the live proof is the learner's
own step 5, and a check must not spend the learner's free allowance.

Verifies: .env exists with both key names present and filled; no
shareable file in this folder contains anything shaped like a real key;
starter_config.py --offline runs and masks both keys; comparison.md
holds a verdict that is no longer the placeholder.

Every line is explained in the comment above it (Beginner Code Rule).
"""

# `re` is the pattern-matching tool: it finds text shaped like something
# (here, a real API key) without knowing the exact characters.
import re

# `subprocess` runs starter_config.py in offline mode, exactly as the
# learner runs it, and keeps what it prints.
import subprocess

# `sys` supplies this check's exit code and the running Python's name.
import sys

# `Path` names files the same way on Windows, Mac and Linux.
from pathlib import Path

# The folder this check lives in; everything it inspects sits beside it.
HERE = Path(__file__).resolve().parent

# Patterns shaped like real keys from the two free providers. Groq keys
# start with gsk_ followed by a long run of key characters; Google API
# keys start with AIza followed by a long run. The placeholder values in
# .env.example match neither — deliberately.
KEY_PATTERNS = [r"gsk_[A-Za-z0-9]{20,}", r"AIza[A-Za-z0-9_\-]{20,}"]

# Files that are safe to share, and therefore must never hold a real
# key. .env itself is NOT in this list: it is the key's proper home.
SHAREABLE = ["README.md", ".env.example", "comparison.md",
             "starter_config.py", "check_aab_004.py"]


def fail(message, fix):
    # One place prints failures, so every failure arrives with its fix.
    print(f"FAIL: {message}")
    print(f"Fix: {fix}")
    return 1


def main():
    # Step 1: the .env file must exist beside this check.
    env_file = HERE / ".env"
    if not env_file.exists():
        return fail(".env not found in exercises/aab-0-04/.",
                    "copy .env.example to .env and fill in your free keys.")

    # Step 2: both key names must be present AND filled with something
    # that is not the placeholder. Presence is read line by line, the
    # same way starter_config.py reads the file.
    values = {}
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            name, value = line.split("=", 1)
            values[name.strip()] = value.strip()
    for needed in ["GROQ_API_KEY", "GEMINI_API_KEY"]:
        if needed not in values:
            return fail(f"{needed} is missing from .env.",
                        f"add a line {needed}= followed by your free key.")
        if not values[needed] or "PASTE-YOUR" in values[needed]:
            return fail(f"{needed} is still the placeholder.",
                        "paste your real free key after the equals sign.")

    # Step 3: the leak scan. Any shareable file matching a key pattern
    # fails the whole check — this is the rule from the lesson, enforced
    # rather than advised.
    for name in SHAREABLE:
        text = (HERE / name).read_text(encoding="utf-8")
        for pattern in KEY_PATTERNS:
            if re.search(pattern, text):
                return fail(f"a real-looking key appears in {name}.",
                            "move it into .env, then revoke the leaked key "
                            "in the provider's console and make a fresh one.")

    # Step 4: run the starter configuration offline. Its output must
    # show both models with keys masked as set — the mask format is
    # three characters, three dots, two characters, and the full key
    # must not appear anywhere in the output.
    result = subprocess.run(
        [sys.executable, str(HERE / "starter_config.py"), "--offline"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print("FAIL: starter_config.py --offline reported an error:")
        print(result.stderr.strip())
        return 1
    for needed, value in values.items():
        if value in result.stdout:
            return fail(f"{needed} was printed in full by --offline mode.",
                        "masking is broken; do not use live mode until fixed.")
    if result.stdout.count("...") < 2:
        return fail("offline output does not show two masked keys.",
                    "both keys must load and mask; re-check steps 1-2.")

    # Step 5: the comparison file must hold the learner's own verdict,
    # not the template placeholder.
    comparison = (HERE / "comparison.md").read_text(encoding="utf-8")
    if "REPLACE-WITH-YOUR-ONE-LINE-VERDICT" in comparison:
        return fail("comparison.md still holds the placeholder verdict.",
                    "run step 5 of the README, then write your one line.")

    # Every step passed: the Workshop Check — all four parts — is done.
    print("PASS: keys safe in .env, configuration loads masked, verdict written.")
    print("Workshop Check COMPLETE: editor, terminal, environment and keys all proven.")
    return 0


# Standard doorway: run main() only when this file is run directly.
if __name__ == "__main__":
    sys.exit(main())
