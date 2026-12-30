"""Static AI-eval dashboard generator (stdlib only).
Turns eval results (name, score, threshold) into one self-contained
HTML file: no JS frameworks, no external assets, honest numbers only."""
import html
def render(results, title="AI Evaluation Dashboard"):
    rows = "".join(
        f'<tr><td>{html.escape(n)}</td><td>{s:.2f}</td><td>{t:.2f}</td>'
        f'<td class="{"pass" if s>=t else "fail"}">{"PASS" if s>=t else "FAIL"}</td></tr>'
        for n,s,t in results)
    passed = sum(1 for _,s,t in results if s>=t)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>
<style>body{{font-family:system-ui;margin:2rem;color:#14202e}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #c9d2dc;padding:.5rem .75rem;text-align:left}}.pass{{color:#0a6b2d;font-weight:700}}
.fail{{color:#a11;font-weight:700}}</style></head><body><h1>{html.escape(title)}</h1>
<p>{passed}/{len(results)} checks passing their threshold.</p>
<table><tr><th>Check</th><th>Score</th><th>Threshold</th><th>Result</th></tr>{rows}</table>
</body></html>"""
if __name__ == "__main__":
    demo = [("RAG citations",0.92,0.85),("Refusal accuracy",0.88,0.85),("Tool approval gate",1.0,1.0)]
    open("dashboard.html","w",encoding="utf-8").write(render(demo))
    print("wrote dashboard.html")
