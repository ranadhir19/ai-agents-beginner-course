#!/usr/bin/env python3
"""AAB 2.01 exercise check: a proper tool definition, and errors
returned as data instead of a crash.

Every line of this check is explained in the comment above it, under
the course's Beginner Code Rule: what the line does, and why it is
there.
"""

# `importlib` loads another Python file as a box of named values.
import importlib.util

# `sys` carries the PASS or FAIL exit code back to the terminal.
import sys

# `Path` names files in a way that works on every system.
from pathlib import Path

# The folder this check lives in; tools_proper.py sits beside it.
HERE = Path(__file__).resolve().parent

# The file under test, named once so messages cannot disagree.
TARGET = HERE / "tools_proper.py"


def main():
    if not TARGET.exists():
        print("FAIL: tools_proper.py not found next to this check.")
        return 1
    spec = importlib.util.spec_from_file_location("aab201_answers", TARGET)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    failures = []

    # The given adding tool must still behave as it did in Phase 1.
    if getattr(mod, "add", lambda a, b: None)(18, 24) != 42:
        failures.append("add(18, 24) no longer returns 42 - the given tool was edited.")

    # The definition must carry name, a model-facing description,
    # and the two required number arguments.
    d = getattr(mod, "TOOL_DEFINITION", {})
    if not isinstance(d, dict) or d.get("name") != "add":
        failures.append("TOOL_DEFINITION name must be 'add'.")
    desc = str(d.get("description", "")) if isinstance(d, dict) else ""
    if len(desc) < 40:
        failures.append("TOOL_DEFINITION description is missing or too short - write it for the model, saying when to use the tool.")
    params = d.get("parameters", {}) if isinstance(d, dict) else {}
    props = params.get("properties", {}) if isinstance(params, dict) else {}
    for arg in ("a", "b"):
        if arg not in props:
            failures.append(f"TOOL_DEFINITION parameters must describe argument {arg!r}.")
    required = params.get("required", []) if isinstance(params, dict) else []
    if set(required) != {"a", "b"}:
        failures.append("TOOL_DEFINITION parameters required must be exactly 'a' and 'b'.")

    # A good request returns success data; wrong requests return
    # error data and must never raise.
    handle = getattr(mod, "handle_request", None)
    if handle is None:
        failures.append("handle_request is missing.")
    else:
        try:
            good = handle("add", {"a": 18, "b": 24})
            if not (isinstance(good, dict) and good.get("ok") is True and good.get("result") == 42):
                failures.append("handle_request('add', 18, 24) must return {'ok': True, 'result': 42}.")
        except Exception as exc:
            failures.append(f"handle_request raised on a good request: {exc}")
        for label, args in [("unknown tool", ("multiply", {"a": 2, "b": 3})), ("missing argument", ("add", {"a": 18}))]:
            try:
                bad = handle(*args)
                if not (isinstance(bad, dict) and bad.get("ok") is False and len(str(bad.get("error", ""))) >= 10):
                    failures.append(f"handle_request must return {{'ok': False, 'error': a plain sentence}} for the {label} case.")
            except Exception as exc:
                failures.append(f"handle_request raised on the {label} case instead of returning error data: {exc}")

    if failures:
        print("FAIL:")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS: the adding tool has a proper definition, and wrong requests return errors as data.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
