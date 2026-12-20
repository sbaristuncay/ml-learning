from solution import Database


def test_set_and_get():
    db = Database()
    assert db.get(1, "user1", "name") is None
    db.set(2, "user1", "name", "Ada")
    db.set(3, "user1", "city", "Oxford")
    assert db.get(4, "user1", "name") == "Ada"
    assert db.get(5, "user1", "city") == "Oxford"
    assert db.get(6, "user1", "email") is None
    assert db.get(7, "user2", "name") is None


def test_overwrite():
    db = Database()
    db.set(1, "k", "f", "old")
    db.set(2, "k", "f", "new")
    assert db.get(3, "k", "f") == "new"


def test_compare_and_set():
    db = Database()
    db.set(1, "k", "f", "a")
    assert db.compare_and_set(2, "k", "f", "wrong", "b") is False
    assert db.get(3, "k", "f") == "a"
    assert db.compare_and_set(4, "k", "f", "a", "b") is True
    assert db.get(5, "k", "f") == "b"
    assert db.compare_and_set(6, "k", "missing", "a", "b") is False
    assert db.compare_and_set(7, "nokey", "f", "a", "b") is False


def test_compare_and_delete():
    db = Database()
    db.set(1, "k", "f", "a")
    assert db.compare_and_delete(2, "k", "f", "b") is False
    assert db.compare_and_delete(3, "k", "f", "a") is True
    assert db.get(4, "k", "f") is None
    assert db.compare_and_delete(5, "k", "f", "a") is False
