from rag import Index
idx=Index([("d1","Leave","Annual leave is 30 days."),("d2","Remote","Remote work two days weekly.")])
def test_citation(): r=idx.answer("annual leave days"); assert r["citations"][0]["id"]=="d1"
def test_refuse(): r=idx.answer("quantum stock price"); assert r["citations"]==[] and "don't know" in r["answer"]
