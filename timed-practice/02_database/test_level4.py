from solution import Database


def test_backup_counts_live_records():
    db = Database()
    db.set(1, "a", "f", "1")
    db.set(2, "b", "f", "2")
    db.set_with_ttl(3, "c", "f", "3", 2)       # gone at 5
    assert db.backup(4) == 3
    assert db.backup(6) == 2
    db.compare_and_delete(7, "a", "f", "1")    # record a now empty
    assert db.backup(8) == 1


def test_restore_replaces_everything():
    db = Database()
    db.set(1, "a", "f", "1")
    db.backup(2)
    db.set(3, "a", "f", "changed")
    db.set(4, "b", "g", "new")
    db.restore(5, 2)
    assert db.get(6, "a", "f") == "1"
    assert db.get(7, "b", "g") is None


def test_restore_picks_latest_backup_before_time():
    db = Database()
    db.set(1, "a", "f", "v1")
    db.backup(2)
    db.set(3, "a", "f", "v2")
    db.backup(4)
    db.set(5, "a", "f", "v3")
    db.restore(6, 3)          # latest backup at or before 3 is the one at 2
    assert db.get(7, "a", "f") == "v1"
    db.restore(8, 100)        # latest overall is the one at 4
    assert db.get(9, "a", "f") == "v2"


def test_restore_with_no_backup_does_nothing():
    db = Database()
    db.set(5, "a", "f", "v")
    db.backup(10)
    db.restore(11, 9)
    assert db.get(12, "a", "f") == "v"


def test_restore_recomputes_ttl():
    db = Database()
    db.set_with_ttl(10, "a", "f", "v", 10)     # alive [10, 20)
    db.backup(15)                               # 5 units left
    db.restore(100, 15)                         # alive [100, 105)
    assert db.get(104, "a", "f") == "v"
    assert db.get(105, "a", "f") is None


def test_backup_not_changed_by_later_writes():
    db = Database()
    db.set(1, "a", "f", "orig")
    db.backup(2)
    db.set(3, "a", "f", "mutated")
    db.set(4, "a", "g", "extra")
    db.restore(5, 2)
    assert db.scan(6, "a") == ["f(orig)"]
