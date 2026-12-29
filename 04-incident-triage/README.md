# 04 Incident Triage
Keyword classification + impact-based priority + runbook. Human confirms before action.
## Architecture
Report -> classify -> priority from category x impact -> runbook -> human owner.
## Security
No auto-remediation. Security incidents preserve evidence first.
## Run / Tests
`python3 triage.py` · `python3 -m pytest -q`
