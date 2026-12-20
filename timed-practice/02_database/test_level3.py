from solution import Database


def test_ttl_boundaries():
    db = Database()
    db.set_with_ttl(10, "k", "f", "v", 5)      # alive during [10, 15)
    assert db.get(10, "k", "f") == "v"
    assert db.get(14, "k", "f") == "v"
    assert db.get(15, "k", "f") is None


def test_expired_field_invisible_everywhere():
    db = Database()
    db.set(1, "k", "keep", "x")
    db.set_with_ttl(2, "k", "temp", "y", 3)    # gone at 5
    assert db.scan(4, "k") == ["keep(x)", "temp(y)"]
    assert db.scan(5, "k") == ["keep(x)"]
    assert db.scan_by_prefix(6, "k", "te") == []
    assert db.compare_and_set(7, "k", "temp", "y", "z") is False
    assert db.compare_and_delete(8, "k", "temp", "y") is False


def test_plain_set_removes_ttl():
    db = Database()
    db.set_with_ttl(1, "k", "f", "v", 2)
    db.set(2, "k", "f", "w")
    assert db.get(100, "k", "f") == "w"


def test_compare_and_set_with_ttl():
    db = Database()
    db.set(1, "k", "f", "a")
    assert db.compare_and_set_with_ttl(2, "k", "f", "nope", "b", 10) is False
    assert db.compare_and_set_with_ttl(3, "k", "f", "a", "b", 10) is True   # alive [3, 13)
    assert db.get(12, "k", "f") == "b"
    assert db.get(13, "k", "f") is None


def test_compare_and_set_without_ttl_clears_ttl():
    db = Database()
    db.set_with_ttl(1, "k", "f", "a", 5)
    assert db.compare_and_set(2, "k", "f", "a", "b") is True
    assert db.get(50, "k", "f") == "b"
