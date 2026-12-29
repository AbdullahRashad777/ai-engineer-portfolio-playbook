# 05 AI Evaluation Harness
Golden cases, deterministic scoring, pass threshold. Run before every prompt/model change.
## Architecture
Golden set -> system under test -> scorer -> report (average, pass count, per-case).
## Security
Golden data contains no secrets or personal data. Scores are evidence, not vibes.
## Run / Tests
`python3 evaluate.py` · `python3 -m pytest -q`
