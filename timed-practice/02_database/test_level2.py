from solution import Database


def test_scan_sorted():
    db = Database()
    db.set(1, "k", "zeta", "1")
    db.set(2, "k", "alpha", "2")
    db.set(3, "k", "mid", "3")
    assert db.scan(4, "k") == ["alpha(2)", "mid(3)", "zeta(1)"]


def test_scan_missing_or_empty():
    db = Database()
    assert db.scan(1, "nokey") == []
    db.set(2, "k", "f", "v")
    db.compare_and_delete(3, "k", "f", "v")
    assert db.scan(4, "k") == []


def test_scan_by_prefix():
    db = Database()
    db.set(1, "k", "apple", "1")
    db.set(2, "k", "apricot", "2")
    db.set(3, "k", "banana", "3")
    assert db.scan_by_prefix(4, "k", "ap") == ["apple(1)", "apricot(2)"]
    assert db.scan_by_prefix(5, "k", "c") == []
    assert db.scan_by_prefix(6, "k", "") == ["apple(1)", "apricot(2)", "banana(3)"]
