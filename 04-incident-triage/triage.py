"""Incident triage: classify, prioritise, attach runbook."""
RUNBOOKS={"outage":"Check health endpoint, recent deploys, rollback if needed, notify users.",
"security":"Isolate affected system, preserve logs, rotate credentials, escalate to security.",
"performance":"Check CPU/memory, slow queries, cache, scale horizontally.",
"data":"Stop writes, snapshot, verify backups, reconcile records."}
KEYWORDS={"outage":["down","outage","unavailable","500"],"security":["breach","hack","leak","unauthorized"],
"performance":["slow","timeout","latency"],"data":["corrupt","missing records","duplicate"]}
def triage(text, users_affected=0):
    t=text.lower(); cat="general"; best=0
    for c,words in KEYWORDS.items():
        s=sum(w in t for w in words)
        if s>best: best,cat=s,c
    priority="P1" if cat in("outage","security") and users_affected>=100 else "P2" if cat in("outage","security","data") else "P3"
    return {"category":cat,"priority":priority,"runbook":RUNBOOKS.get(cat,"Collect logs, reproduce, assign owner.")}
if __name__=="__main__": print(triage("Site down, 500 errors",500)); print(triage("Page is slow",5))
