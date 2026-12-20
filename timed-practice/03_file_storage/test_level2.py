from solution import FileStorage


def make_fs():
    fs = FileStorage()
    fs.add_file("data/b.csv", 300)
    fs.add_file("data/a.csv", 300)
    fs.add_file("data/c.csv", 50)
    fs.add_file("img/x.png", 1000)
    return fs


def test_n_largest_sorting_and_ties():
    fs = make_fs()
    assert fs.get_n_largest("data/", 2) == ["data/a.csv(300)", "data/b.csv(300)"]
    assert fs.get_n_largest("data/", 10) == ["data/a.csv(300)", "data/b.csv(300)", "data/c.csv(50)"]


def test_n_largest_all_and_none():
    fs = make_fs()
    assert fs.get_n_largest("", 1) == ["img/x.png(1000)"]
    assert fs.get_n_largest("zzz", 3) == []


def test_n_largest_after_delete():
    fs = make_fs()
    fs.delete_file("data/a.csv")
    assert fs.get_n_largest("data/", 1) == ["data/b.csv(300)"]
