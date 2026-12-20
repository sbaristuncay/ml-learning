"""Reference solutions for 00_warmup. Compare AFTER you have tried each one."""

import bisect
import copy
from collections import Counter, defaultdict


def count_words(text):
    return dict(Counter(text.lower().split()))


def most_common_word(text):
    counts = count_words(text)
    return min(counts, key=lambda w: (-counts[w], w))


def sort_scores(scores):
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def format_entries(pairs):
    return [f"{name}({value})" for name, value in pairs]


def evens_squared(numbers):
    return [n * n for n in numbers if n % 2 == 0]


def group_by_first_letter(words):
    groups = defaultdict(list)
    for w in words:
        groups[w[0]].append(w)
    return {letter: sorted(ws) for letter, ws in groups.items()}


def nested_set(store, key, field, value):
    store.setdefault(key, {})[field] = value
    return store


def with_prefix(names, prefix):
    return sorted(n for n in names if n.startswith(prefix))


def top_n(scores, n):
    return [name for name, _ in sort_scores(scores)[:n]]


def value_at(history, t):
    times = [time for time, _ in history]
    i = bisect.bisect_right(times, t)
    return None if i == 0 else history[i - 1][1]


def safe_snapshot(store):
    return copy.deepcopy(store)


class Counter2:
    def __init__(self):
        self.counts = {}

    def add(self, item):
        self.counts[item] = self.counts.get(item, 0) + 1
        return self.counts[item]

    def remove(self, item):
        if item not in self.counts:
            return False
        self.counts[item] -= 1
        if self.counts[item] == 0:
            del self.counts[item]
        return True

    def total(self):
        return sum(self.counts.values())
