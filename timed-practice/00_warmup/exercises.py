"""Python warm-up: 12 small exercises. NOT timed.

Fill in each function, then run:   pytest 00_warmup/test_warmup.py -v
Each exercise drills one pattern that the timed problems use again and again.
If you are stuck for more than 10 minutes on one, look at the hint, then the
reference solution, then delete your attempt and write it again from memory.
"""


# 1. Dictionaries: counting
def count_words(text):
    """Return a dict mapping each lower-cased word to how often it appears.
    count_words("the cat The dog") -> {"the": 2, "cat": 1, "dog": 1}
    Hint: text.lower().split(); dict.get(word, 0) + 1, or collections.Counter.
    """
    pass


# 2. Picking the best with a tie-break
def most_common_word(text):
    """Return the most frequent word; if tied, the alphabetically first.
    most_common_word("b a b a c") -> "a"
    Hint: min(..., key=lambda w: (-count, w))
    """
    pass


# 3. Sorting with a key: THE most important pattern
def sort_scores(scores):
    """scores is a dict name -> int. Return a list of (name, score) tuples,
    highest score first, ties broken by name A->Z.
    sort_scores({"b": 2, "a": 2, "c": 5}) -> [("c", 5), ("a", 2), ("b", 2)]
    Hint: sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    """
    pass


# 4. f-strings
def format_entries(pairs):
    """Turn [("acc1", 300), ("acc2", 5)] into ["acc1(300)", "acc2(5)"].
    Hint: f"{name}({value})" inside a list comprehension.
    """
    pass


# 5. List comprehension with a filter
def evens_squared(numbers):
    """Return the squares of the even numbers, in order.
    evens_squared([1, 2, 3, 4]) -> [4, 16]
    """
    pass


# 6. Grouping
def group_by_first_letter(words):
    """Return a dict: first letter -> sorted list of words starting with it.
    group_by_first_letter(["bob", "amy", "ben"]) -> {"b": ["ben", "bob"], "a": ["amy"]}
    Hint: collections.defaultdict(list)
    """
    pass


# 7. Dictionary of dictionaries
def nested_set(store, key, field, value):
    """Set store[key][field] = value, creating store[key] if needed. Return store.
    Hint: store.setdefault(key, {})[field] = value
    """
    pass


# 8. String prefixes
def with_prefix(names, prefix):
    """Return the names starting with prefix, sorted A->Z."""
    pass


# 9. Top n
def top_n(scores, n):
    """Return the names of the n highest scores (same ordering as exercise 3).
    If n is bigger than the number of names, return them all.
    Hint: reuse sort_scores, then slice [:n] (slicing never raises an error).
    """
    pass


# 10. History lookup
def value_at(history, t):
    """history is a list of (time, value) sorted by time.
    Return the value of the last entry with time <= t, or None if there is none.
    value_at([(1, "a"), (5, "b")], 4) -> "a";   value_at(..., 0) -> None
    Hint: a simple loop is fine; bisect.bisect_right is the fast version.
    """
    pass


# 11. Copies that don't change later
def safe_snapshot(store):
    """Return a copy of a dict-of-dicts that is NOT affected when `store` changes later.
    Hint: dict(store) or store.copy() is NOT enough for nested dicts. Use copy.deepcopy.
    """
    pass


# 12. A small class with state
class Counter2:
    """Track counts of items.
    add(item) -> new count of that item
    remove(item) -> True if the item was present (decrease by 1; forget it at 0), else False
    total() -> total count of all items
    """

    def __init__(self):
        pass

    def add(self, item):
        pass

    def remove(self, item):
        pass

    def total(self):
        pass
