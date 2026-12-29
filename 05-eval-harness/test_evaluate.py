from evaluate import run, score_case
def test_exact(): assert score_case("Cairo","cairo")==1.0
def test_run(): r=run([{"input":"a","expected":"yes"}],lambda q:"yes"); assert r["passed"]==1 and r["average"]==1.0
def test_fail(): r=run([{"input":"a","expected":"yes"}],lambda q:"no"); assert r["passed"]==0
