# 02 Tool-Calling Agent
Allowlist only; write tools need explicit human approval; every call logged.
## Architecture
Request -> allowlist check -> read/write classification -> approval gate -> execute -> audit log.
## Security
Default deny, least privilege, no shell/eval, approval before side effects.
## Run / Tests
`python3 agent.py` · `python3 -m pytest -q`
