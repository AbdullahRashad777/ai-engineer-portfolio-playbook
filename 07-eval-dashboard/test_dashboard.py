from dashboard import render
def test_counts(): assert "2/3 checks" in render([("a",.9,.8),("b",.7,.8),("c",1,1)])
def test_escapes(): assert "<script>" not in render([("<script>",1,1)])
def test_fail_label(): assert "FAIL" in render([("a",.1,.9)])
