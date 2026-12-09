import pytest
from core.generator import generate_password, generate_multiple

def test_default_generation():
    p = generate_password()
    assert len(p) == 16
    assert any(c.isupper() for c in p) and any(c.islower() for c in p) and any(c.isdigit() for c in p)

def test_length_bounds():
    assert len(generate_password(8)) == 8
    assert len(generate_password(128)) == 128
    with pytest.raises(ValueError): generate_password(7)

def test_selected_groups():
    p = generate_password(12, uppercase=False, lowercase=True, numbers=False, special=False)
    assert p.islower()

def test_no_group_and_multiple():
    with pytest.raises(ValueError): generate_password(12, False, False, False, False)
    assert len(generate_multiple(3, length=12)) == 3
