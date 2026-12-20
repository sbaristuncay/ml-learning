from solution import FileStorage


def test_backup_and_restore():
    fs = FileStorage()
    fs.add_user("ana", 1000)
    fs.add_file_by("ana", "f1", 10)
    fs.add_file_by("ana", "f2", 20)
    assert fs.backup_user("ana") == 2
    fs.delete_file("f1")
    fs.add_file_by("ana", "f3", 30)
    assert fs.restore_user("ana") == 2
    assert fs.get_file_size("f1") == 10
    assert fs.get_file_size("f2") == 20
    assert fs.get_file_size("f3") is None


def test_invalid_users():
    fs = FileStorage()
    assert fs.backup_user("nobody") is None
    assert fs.backup_user("admin") is None
    assert fs.restore_user("nobody") is None
    assert fs.restore_user("admin") is None


def test_restore_without_backup_deletes_all():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_file_by("ana", "f1", 10)
    assert fs.restore_user("ana") == 0
    assert fs.get_file_size("f1") is None


def test_restore_skips_names_taken_by_others():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_user("bo", 100)
    fs.add_file_by("ana", "shared", 10)
    fs.add_file_by("ana", "mine", 5)
    fs.backup_user("ana")
    fs.delete_file("shared")
    fs.add_file_by("bo", "shared", 99)
    assert fs.restore_user("ana") == 1
    assert fs.get_file_size("shared") == 99
    assert fs.get_file_size("mine") == 5


def test_backup_overwritten():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_file_by("ana", "f1", 10)
    fs.backup_user("ana")
    fs.add_file_by("ana", "f2", 10)
    assert fs.backup_user("ana") == 2
    fs.delete_file("f1")
    fs.delete_file("f2")
    assert fs.restore_user("ana") == 2


def test_merge_discards_second_users_backup():
    fs = FileStorage()
    fs.add_user("ana", 100)
    fs.add_user("bo", 100)
    fs.add_file_by("ana", "a1", 10)
    fs.add_file_by("bo", "b1", 10)
    fs.backup_user("ana")
    fs.backup_user("bo")
    fs.merge_user("ana", "bo")
    # ana's backup only has a1, so restoring drops b1
    assert fs.restore_user("ana") == 1
    assert fs.get_file_size("a1") == 10
    assert fs.get_file_size("b1") is None
