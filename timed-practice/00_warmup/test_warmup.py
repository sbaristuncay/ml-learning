from exercises import (Counter2, count_words, evens_squared, format_entries,
                       group_by_first_letter, most_common_word, nested_set,
                       safe_snapshot, sort_scores, top_n, value_at, with_prefix)


def test_01_count_words():
    assert count_words("the cat The dog") == {"the": 2, "cat": 1, "dog": 1}
    assert count_words("") == {}


def test_02_most_common_word():
    assert most_common_word("b a b a c") == "a"
    assert most_common_word("x y y") == "y"


def test_03_sort_scores():
    assert sort_scores({"b": 2, "a": 2, "c": 5}) == [("c", 5), ("a", 2), ("b", 2)]


def test_04_format_entries():
    assert format_entries([("acc1", 300), ("acc2", 5)]) == ["acc1(300)", "acc2(5)"]
    assert format_entries([]) == []


def test_05_evens_squared():
    assert evens_squared([1, 2, 3, 4]) == [4, 16]
    assert evens_squared([1, 3]) == []


def test_06_group_by_first_letter():
    assert group_by_first_letter(["bob", "amy", "ben"]) == {"b": ["ben", "bob"], "a": ["amy"]}


def test_07_nested_set():
    store = {}
    nested_set(store, "k", "f", "v")
    nested_set(store, "k", "g", "w")
    assert store == {"k": {"f": "v", "g": "w"}}


def test_08_with_prefix():
    assert with_prefix(["apricot", "banana", "apple"], "ap") == ["apple", "apricot"]
    assert with_prefix(["x"], "y") == []


def test_09_top_n():
    scores = {"b": 2, "a": 2, "c": 5}
    assert top_n(scores, 2) == ["c", "a"]
    assert top_n(scores, 10) == ["c", "a", "b"]


def test_10_value_at():
    h = [(1, "a"), (5, "b"), (9, "c")]
    assert value_at(h, 0) is None
    assert value_at(h, 1) == "a"
    assert value_at(h, 4) == "a"
    assert value_at(h, 5) == "b"
    assert value_at(h, 100) == "c"


def test_11_safe_snapshot():
    store = {"k": {"f": "v"}}
    snap = safe_snapshot(store)
    store["k"]["f"] = "changed"
    store["new"] = {}
    assert snap == {"k": {"f": "v"}}


def test_12_counter_class():
    c = Counter2()
    assert c.add("x") == 1
    assert c.add("x") == 2
    assert c.add("y") == 1
    assert c.total() == 3
    assert c.remove("x") is True
    assert c.remove("z") is False
    assert c.remove("y") is True
    assert c.remove("y") is False
    assert c.total() == 1
