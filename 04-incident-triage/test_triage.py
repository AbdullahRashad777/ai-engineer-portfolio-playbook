from triage import triage
def test_p1(): assert triage("outage down",1000)["priority"]=="P1"
def test_security(): assert triage("data leak breach")["category"]=="security"
def test_runbook(): assert triage("slow timeout")["runbook"]
