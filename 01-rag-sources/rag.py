"""TF-IDF retrieval with citations. Stdlib only, no LLM: extractive answers."""
import math, re
from collections import Counter
def tok(t): return re.findall(r"[a-z0-9\u0600-\u06ff]+", t.lower())
class Index:
    def __init__(self, docs): # docs: list of (id,title,text)
        self.docs=docs; self.tf=[]; df=Counter()
        for _,_,text in docs:
            c=Counter(tok(text)); self.tf.append(c); df.update(c.keys())
        n=len(docs); self.idf={w:math.log((n+1)/(d+1))+1 for w,d in df.items()}
    def search(self, q, k=3):
        qt=Counter(tok(q)); scored=[]
        for i,c in enumerate(self.tf):
            s=sum(qt[w]*c.get(w,0)*self.idf.get(w,0)**2 for w in qt)
            norm=math.sqrt(sum((v*self.idf.get(w,0))**2 for w,v in c.items())) or 1
            scored.append((s/norm,i))
        return [(self.docs[i],round(s,4)) for s,i in sorted(scored,reverse=True)[:k] if s>0]
    def answer(self, q, threshold=0.5):
        hits=self.search(q)
        if not hits or hits[0][1]<threshold:
            return {"answer":"I don't know based on the provided sources.","citations":[]}
        (doc_id,title,text),score=hits[0]
        return {"answer":text.strip(),"citations":[{"id":doc_id,"title":title,"score":score}]}
if __name__=="__main__":
    idx=Index([("d1","Leave Policy","Annual leave is 30 days per year."),("d2","Remote","Remote work is allowed two days weekly.")])
    print(idx.answer("How many annual leave days?")); print(idx.answer("What is the stock price?"))
