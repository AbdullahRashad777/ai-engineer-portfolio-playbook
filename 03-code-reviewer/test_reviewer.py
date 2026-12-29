from reviewer import review
def test_critical_first(): f=review("eval(x)\npassword='secret'"); assert f[0]["severity"]=="critical"
def test_clean(): assert review("x=1+2\n")==[]
def test_syntax(): assert review("def (:")[0]["severity"]=="critical"
