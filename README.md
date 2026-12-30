# AI Engineer Portfolio Playbook — Abdallah Rashad Oweinah

![Python](https://img.shields.io/badge/Python-stdlib%20only-14202e) ![Tests](https://img.shields.io/badge/tests-21%2F21%20passing-0a6b2d) ![API keys](https://img.shields.io/badge/API%20keys-none-d4af37) ![License](https://img.shields.io/badge/original%20work-Abdallah%20Rashad%20Oweinah-14202e)

## بالعربي
سبعة مشاريع صغيرة أصلية بـPython فقط، بدون مفاتيح API، تثبت مهارات مهندس ذكاء اصطناعي: استرجاع بمصادر، وكيل أدوات بموافقة بشرية، مراجعة كود، فرز حوادث، تقييم، وكيل صوتي عربي، ولوحة تقييم بصرية. كل مشروع مختبر، وكل قرار موثّق.

## English
Seven small original Python stdlib-only projects proving AI engineering skills. No API keys, no external calls, deterministic and testable from day one.

![Architecture](architecture.svg)

| # | Project | Proves | Demo |
|---|---|---|---|
| 01 | [RAG with Sources](01-rag-sources/) | retrieval, citations, refusal of unknown | cited answer + honest refusal |
| 02 | [Tool-Calling Agent](02-tool-agent/) | allowlist, human approval gate, audit log | write tool waits for approval |
| 03 | [AI Code Reviewer](03-code-reviewer/) | AST static analysis, severity ranking | critical/high/medium findings |
| 04 | [Incident Triage](04-incident-triage/) | classification, P1–P3 priority, runbooks | outage → P1 + runbook |
| 05 | [Evaluation Harness](05-eval-harness/) | golden cases, scoring, pass threshold | average + per-case report |
| 06 | [Arabic Voice Agent Core](06-arabic-voice-agent/) | Arabic normalization, intent routing, refusal | Arabic intents + human handoff |
| 07 | [Visual Eval Dashboard](07-eval-dashboard/) | static HTML report, honest numbers | pass/fail vs threshold |

## Verified results (30 Dec 2026)
- **21/21 tests passing** across all seven projects (run locally, stdlib only).
- Every demo main runs with `python3 <main>.py` inside its folder; tests with `python3 -m pytest -q`.
- Scoring: see [SCORING-RUBRIC.md](SCORING-RUBRIC.md) and [CHECKLIST.md](CHECKLIST.md).

## Design principles
Human approval before side effects · citations or refusal · deterministic core, LLM explains never invents · evaluation before every change · no secrets, no fake numbers.

## Author
Abdallah Rashad Oweinah — Head of ICT / AI builder, 15+ years in Egypt, the UAE and Malta.
Portfolio: https://portfolio.ict-master.io · LinkedIn: https://www.linkedin.com/in/abdallahrashad777/ · abdallah.ewina@gmail.com
