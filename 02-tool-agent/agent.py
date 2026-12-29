"""Allowlisted tool agent with human approval gate for write actions."""
TOOLS={"add":lambda a,b:a+b,"upper":lambda s:str(s).upper(),"send_email":lambda to,body:f"sent to {to}"}
WRITE={"send_email"}
class Agent:
    def __init__(self, approve=lambda name,args: False): self.approve=approve; self.log=[]
    def call(self,name,**args):
        if name not in TOOLS: return {"error":"tool not allowlisted"}
        if name in WRITE and not self.approve(name,args):
            self.log.append((name,"blocked")); return {"status":"pending_human_approval"}
        r=TOOLS[name](**args); self.log.append((name,"executed")); return {"status":"ok","result":r}
if __name__=="__main__":
    a=Agent(); print(a.call("add",a=2,b=3)); print(a.call("send_email",to="x@y.z",body="hi")); print(a.call("delete_all"))
