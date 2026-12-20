# Problem 2: In-memory database (4 levels, 90 minutes)

Implement the class `Database` in `solution.py`. The database stores **records**: each record
has a `key`, and each record holds several `field -> value` pairs (all strings).
Think of it as a dictionary of dictionaries. Every method gets a `timestamp` (integer,
always increasing between calls).

Suggested time split: Level 1: 15 min · Level 2: 15 min · Level 3: 25 min · Level 4: 35 min.

---

## Level 1: set, get, compare-and-set

- `set(timestamp, key, field, value) -> None`
  Store `value` in `field` of record `key`, creating the record if needed and overwriting any old value.

- `get(timestamp, key, field) -> str | None`
  Return the value, or `None` if the record or field does not exist.

- `compare_and_set(timestamp, key, field, expected_value, new_value) -> bool`
  If the field exists **and** its current value equals `expected_value`, set it to `new_value`
  and return `True`. Otherwise change nothing and return `False`.

- `compare_and_delete(timestamp, key, field, expected_value) -> bool`
  If the field exists and equals `expected_value`, delete the field and return `True`. Otherwise `False`.

Run: `pytest 02_database/test_level1.py`

---

## Level 2: scanning

- `scan(timestamp, key) -> list[str]`
  Return all fields of the record as `"field(value)"`, sorted by field name alphabetically.
  Return `[]` if the record does not exist or has no fields.

- `scan_by_prefix(timestamp, key, prefix) -> list[str]`
  Same, but only fields whose name starts with `prefix`.

Run: `pytest 02_database/test_level2.py`

---

## Level 3: time-to-live (TTL)

- `set_with_ttl(timestamp, key, field, value, ttl) -> None`
  Like `set`, but the field only exists during `[timestamp, timestamp + ttl)`: it is
  visible at `timestamp + ttl - 1` and gone at `timestamp + ttl`.

- `compare_and_set_with_ttl(timestamp, key, field, expected_value, new_value, ttl) -> bool`
  Like `compare_and_set`, but the new value gets a TTL starting at `timestamp`.

An expired field behaves exactly as if it did not exist, for **every** method
(get, compare-and-set, compare-and-delete, scans). A plain `set` creates a field with no expiry,
even if it overwrites a field that had a TTL.

Run: `pytest 02_database/test_level3.py`

---

## Level 4: backup and restore

- `backup(timestamp) -> int`
  Save a copy of the whole database as it is at `timestamp`. Return the number of records that
  have at least one live (non-expired) field. For fields with a TTL, the backup remembers how much
  lifetime they **had left** at backup time.

- `restore(timestamp, timestamp_to_restore) -> None`
  Replace the whole database with the latest backup made at or before `timestamp_to_restore`.
  Fields restored with a TTL get their remaining lifetime counted from the **restore** `timestamp`:
  a field with 5 units left at backup time expires at `timestamp + 5`.
  If there is no such backup, do nothing. Later changes must not alter a saved backup.

Run: `pytest 02_database/test_level4.py`
