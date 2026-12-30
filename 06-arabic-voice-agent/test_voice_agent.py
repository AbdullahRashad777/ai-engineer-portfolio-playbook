from voice_agent import route, normalize
def test_greeting(): assert route("السلام عليكم")["intent"]=="greeting"
def test_schedule_needs_human(): r=route("عايز اجتماع بكرة"); assert r["intent"]=="schedule" and r["needs_human"]
def test_unknown_refuses(): assert route("الجو عامل ايه")["intent"]=="unknown"
def test_normalize_diacritics(): assert normalize("السَّلَام")=="السلام"
