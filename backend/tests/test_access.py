from app.access import has_access
def test_access_allowed():
    assert has_access("confidential","internal") is True
    assert has_access("internal","public") is True
def test_access_denied():
    assert has_access("internal","secret") is False
    assert has_access("public","confidential") is False
def test_unknown_level_denied():
    assert has_access("unknown","public") is False
