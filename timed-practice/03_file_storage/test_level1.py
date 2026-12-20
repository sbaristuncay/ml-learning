from solution import FileStorage


def test_add_and_get():
    fs = FileStorage()
    assert fs.add_file("a.txt", 100) is True
    assert fs.add_file("a.txt", 200) is False
    assert fs.get_file_size("a.txt") == 100
    assert fs.get_file_size("b.txt") is None


def test_delete():
    fs = FileStorage()
    fs.add_file("a.txt", 100)
    assert fs.delete_file("a.txt") == 100
    assert fs.delete_file("a.txt") is None
    assert fs.get_file_size("a.txt") is None
    assert fs.add_file("a.txt", 5) is True
