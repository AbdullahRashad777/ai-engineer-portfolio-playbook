# 01 RAG with Sources
Extractive TF-IDF retrieval: answer only from retrieved text, always cite, refuse unknown.
## Architecture
Documents -> tokenize -> TF-IDF index -> cosine-ish ranking -> threshold gate -> cited extract or refusal.
## Security
No external calls, no keys. Treat documents as untrusted data, never instructions. Threshold prevents hallucinated answers.
## Run / Tests
`python3 rag.py` · `python3 -m pytest -q` (or run test functions manually)
