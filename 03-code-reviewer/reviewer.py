"""Static code reviewer: AST + pattern checks with severity."""
import ast, re
RULES=[(r"\beval\s*\(","high","eval() can execute arbitrary code"),(r"\bexec\s*\(","high","exec() can execute arbitrary code"),
(r"password\s*=\s*['\"][^'\"]+['\"]","critical","hardcoded password"),(r"except\s*:","medium","bare except hides errors"),
(r"print\s*\(","low","print in production code; use logging")]
def review(src):
    findings=[]
    try: ast.parse(src)
    except SyntaxError as e: return [{"line":e.lineno or 1,"severity":"critical","message":f"syntax error: {e.msg}"}]
    for i,line in enumerate(src.splitlines(),1):
        for pat,sev,msg in RULES:
            if re.search(pat,line,re.I): findings.append({"line":i,"severity":sev,"message":msg})
    order={"critical":0,"high":1,"medium":2,"low":3}
    return sorted(findings,key=lambda f:(order[f["severity"]],f["line"]))
if __name__=="__main__":
    print(review("password='x'\neval(user_input)\ntry:\n pass\nexcept:\n pass\n"))
