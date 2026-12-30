# 06 Arabic Voice Agent Core
Arabic-first intent routing for a voice agent: normalization (diacritics, hamza/taa variants), deterministic scoring, refusal on ambiguity, human approval before any action.
## Architecture
Speech-to-text (external) -> normalize -> intent scoring -> confidence gate -> reply / human handoff -> text-to-speech (external).
## Security
No audio stored, no keys, no action executes without human confirmation. Unknown intent is refused, never guessed.
## Run / Tests
`python3 voice_agent.py` · `python3 -m pytest -q`
