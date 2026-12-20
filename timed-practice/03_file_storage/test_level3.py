from solution import FileStorage


def test_add_user():
    fs = FileStorage()
    assert fs.add_user("ana", 100) is True
    assert fs.add_user("ana", 50) is False
    assert fs.add_user("admin", 10) is False


def test_add_file_by_capacity():
    fs = FileStorage()
    fs.add_user("ana", 100)
    assert fs.add_file_by("ana", "f1", 60) == 40
    assert fs.add_file_by("ana", "f2", 41) is None        # over capacity
    assert fs.add_file_by("ana", "f2", 40) == 0
    assert fs.add_file_by("nobody", "f3", 1) is None
    assert fs.add_file_by("ana", "f1", 1) is None          # name taken


def test_admin_unlimited_and_add_file_is_admin():
    fs = FileStorage()
    fs.add_file("big", 10**9)
    assert fs.add_file_by("admin", "huge", 10**12) is None
    assert fs.get_file_size("huge") == 10**12
    fs.add_user("ana", 10)
    assert fs.add_file_by("ana", "small", 10) == 0


def test_delete_frees_capacity():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_file_by("ana", "f1", 100)
    fs.delete_file("f1")
    assert fs.add_file_by("ana", "f2", 70) == 30


def test_merge_user():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_user("bo", 50)
    fs.add_file_by("ana", "a1", 30)
    fs.add_file_by("bo", "b1", 20)
    assert fs.merge_user("ana", "ana") is None
    assert fs.merge_user("ana", "admin") is None
    assert fs.merge_user("ana", "zed") is None
    assert fs.merge_user("ana", "bo") == 100               # 150 - 50
    assert fs.add_file_by("bo", "x", 1) is None             # bo gone
    assert fs.add_file_by("ana", "a2", 100) == 0
    assert fs.get_file_size("b1") == 20
