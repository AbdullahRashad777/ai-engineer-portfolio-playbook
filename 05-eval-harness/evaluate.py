"""Evaluation harness: golden cases + scoring rubric."""
def score_case(expected, actual):
    e,a=str(expected).lower(),str(actual).lower()
    if e==a: return 1.0
    ew,aw=set(e.split()),set(a.split())
    return round(len(ew&aw)/len(ew),3) if ew else 0.0
def run(cases, fn, pass_threshold=0.8):
    results=[]
    for c in cases:
        actual=fn(c["input"]); s=score_case(c["expected"],actual)
        results.append({"input":c["input"],"expected":c["expected"],"actual":actual,"score":s,"pass":s>=pass_threshold})
    avg=round(sum(r["score"] for r in results)/len(results),3) if results else 0
    return {"average":avg,"passed":sum(r["pass"] for r in results),"total":len(results),"results":results}
if __name__=="__main__":
    print(run([{"input":"2+2","expected":"4"},{"input":"capital Egypt","expected":"Cairo"}], lambda q:{"2+2":"4"}.get(q,"Cairo")))
