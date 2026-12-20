# Timed coding practice

Practice kit for the Anthropic Fellows coding assessment. Candidates report it as a timed (~90 min)
practical Python task: one problem whose spec grows over 4 levels, with tests. These problems are
written in that **style**. They are not the real questions, which nobody outside Anthropic knows.
The skill being tested is building clean, working code **quickly**, and that skill is the same.

## What's here

| Folder | What | Timed? |
| --- | --- | --- |
| `00_warmup/` | 12 small exercises on the Python patterns the problems use | No |
| `01_bank/` | Banking system: transfers, ranking, scheduled payments, merges, history | 90 min |
| `02_database/` | In-memory database: compare-and-set, scans, time-to-live, backups | 90 min |
| `03_file_storage/` | File storage: largest files, users with capacity, backups | 90 min |
| `reference_solutions/` | One clean solution for each. **Only open after an attempt.** | |

## Setup (once)

Put this folder inside your repo, at `~/code/ml-learning/timed-practice/`. Then:

```bash
cd ~/code/ml-learning
source .venv/bin/activate
uv pip install pytest
cd timed-practice
pytest 01_bank/test_level1.py      # should show 5 failed: you haven't written anything yet
```

Run tests **one problem at a time** (all three use a file called `solution.py`).
Add `-v` to see each test's name, and `-x` to stop at the first failure.

## The plan: rusty to fast in 4 stages

**Stage 1, warm-up (week 2, untimed).** Do all of `00_warmup/exercises.py`.
`pytest 00_warmup/test_warmup.py -v`. Use the hints. If one takes more than 10 minutes, read the
reference, close it, and rewrite it from memory. Exercises 3 (sorting with a key) and 11 (deep copy)
come up in almost every problem. Make sure you understand them fully.

**Stage 2, untimed problems (weeks 3–4).** Do Levels 1–2 of each problem with no timer. Then compare
with the reference: how did it store the data? Where are its helper functions? Write down 2 things you'd
copy next time.

**Stage 3, timed (weeks 5–9, twice a week).** Full 90-minute attempts, one problem per session, following
the session routine below. Rotate through the three.

**Stage 4, repeat from scratch (weeks 10 onwards, once a week).** Redo a problem you did more than a week
ago, from an empty `solution.py`. Repeating a problem you've solved before is not cheating: speed comes
from patterns becoming automatic. When all three feel easy, ask Claude for new problems in the same
format (other ideas: library loans, task scheduler, leaderboard, rate limiter, parking garage, inventory).

## The 90-minute session routine

1. **Reset:** save your old attempt (`cp 01_bank/solution.py attempts/bank_<date>.py`) and restore the stub.
2. **Start a timer.** Phone face down. No AI assistants, no autocomplete that writes code for you
   (assume the real test forbids them). Python documentation in a browser tab is fine.
3. **Read Level 1 and its tests first (3 min).** The tests show the exact return types and edge cases.
4. **Pick your data structures before typing (2 min).** Write them as comments in `__init__`.
   Ask: "what will later levels probably add?" (history, users, time…) and leave room for it.
5. **Make the tests pass, then move on.** No polishing until every level is done.
   Run the tests after every method: `pytest 01_bank/test_level1.py -x`.
6. **Only then open the next level.** If time runs out mid-level, that's fine: it's data.
7. **Afterwards (15 min, untimed):** finish anything left, read the reference solution, and fill in a log
   line (below).

## Your log (keep this in `timed-practice/log.md`)

```markdown
| Date | Problem | Levels passed in 90 min | Slowest part | One thing to do differently |
| --- | --- | --- | --- | --- |
| 2027-01-20 | bank | 2 | top_spenders sorting | write the sort key first |
```

**Target by April:** all 4 levels of any problem within 90 minutes, at least twice in a row.
Passing Levels 1–3 in time is already a solid result. Getting there from rusty takes most people
15–25 sessions.

## Python toolkit to know by heart

```python
# sorting with ties: biggest first, then alphabetical
sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))

# formatting results
[f"{name}({value})" for name, value in pairs]

# dict of dicts
store.setdefault(key, {})[field] = value
store.get(key, {}).get(field)            # safe read, returns None if missing

# counting / grouping
from collections import Counter, defaultdict
counts = defaultdict(int); groups = defaultdict(list)

# prefix filter
[n for n in names if n.startswith(prefix)]

# last value at or before time t in a sorted history list
import bisect
i = bisect.bisect_right([t for t, _ in history], t)

# snapshots that later changes can't touch
import copy; snap = copy.deepcopy(store)

# iterate over a dict while deleting from it: copy the keys first
for k in list(d): ...

# ids like "payment1", "payment2"
self.counter += 1; pid = f"payment{self.counter}"
```

## Habits that save the most time

- **Helper methods early:** `_exists(id)`, `_remaining(user)`. Later levels reuse them.
- **One source of truth:** store data once and compute the rest (like `_used()` in the storage
  reference), instead of keeping several counters in sync.
- **Return exactly what the spec says:** `None` vs `False` vs `[]` matters, and tests check it.
- **Read error messages from the bottom up:** pytest shows the failing line and the values it compared.
- **Don't fight the clock on one bug:** after 5 minutes stuck, `print()` the data structure.
