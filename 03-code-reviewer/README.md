# 03 AI Code Reviewer (static core)
Deterministic checks first; an LLM may explain findings but never invent them.
## Architecture
Source -> AST parse -> rule engine -> severity sort -> structured findings.
## Security
Never executes reviewed code. Secrets flagged, never printed in full in reports.
## Run / Tests
`python3 reviewer.py` · `python3 -m pytest -q`
