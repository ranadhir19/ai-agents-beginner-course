# Penny stage v1.1 — AAB 2.01 Tools done properly

Penny's Phase 1 tools gain the standard shape: a proper definition
card for each tool (name, a description written for the model, and
its arguments), and a dispatcher that returns errors as data
instead of crashing. Run it offline: `python penny.py` — the fixed
demonstration ends with a request for a tool Penny does not have,
which comes back as a readable error result, not a crash.

All scenarios are fictional. Penny's household is invented for
this course.
