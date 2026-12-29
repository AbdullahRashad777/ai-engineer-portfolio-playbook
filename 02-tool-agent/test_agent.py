from agent import Agent
def test_allowlist(): assert "error" in Agent().call("rm")
def test_gate(): assert Agent().call("send_email",to="a",body="b")["status"]=="pending_human_approval"
def test_approved(): assert Agent(approve=lambda n,a:True).call("send_email",to="a",body="b")["status"]=="ok"
