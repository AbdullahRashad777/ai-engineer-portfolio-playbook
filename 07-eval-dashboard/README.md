# 07 Visual AI Eval Dashboard
Generates one self-contained HTML report from evaluation results: score vs threshold, pass/fail, no invented numbers.
## Architecture
Eval results -> threshold comparison -> escaped static HTML (no JS, no external assets).
## Security
All labels HTML-escaped; report shows only measured scores.
## Run / Tests
`python3 dashboard.py` then open dashboard.html · `python3 -m pytest -q`
