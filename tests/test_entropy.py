from core.entropy import estimate_entropy, character_pool_size

def test_entropy():
    assert estimate_entropy("") == 0
    assert estimate_entropy("abc") > 0
    assert character_pool_size("aA1!") == 94
