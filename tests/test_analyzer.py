from core.analyzer import analyze_password

def test_weak_common_password():
    result = analyze_password("password123")
    assert result["strength"] == "Weak"
    assert any("commonly" in x for x in result["findings"])

def test_repetition_and_sequence():
    result = analyze_password("aaa12345")
    assert any("repeated" in x for x in result["findings"])
    assert any("sequence" in x for x in result["findings"])

def test_strong_candidate():
    result = analyze_password("T9!qL2@vN7#xP4$m")
    assert result["length"] == 16
