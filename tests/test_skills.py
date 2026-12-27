from matcher.skills import extract_skills


def test_finds_aliases():
    assert extract_skills("Used Postgres and K8s") == {"postgresql", "kubernetes"}


def test_matches_whole_terms_only():
    assert extract_skills("JavaScript and C++.") == {"javascript", "c++"}


def test_no_skills():
    assert extract_skills("I enjoy cooking") == set()