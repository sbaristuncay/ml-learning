# Problem 3: Cloud file storage (4 levels, 90 minutes)

Implement the class `FileStorage` in `solution.py`. It stores files: each file has a unique
`name` (string) and a `size` (positive integer). There are no timestamps in this problem.

Suggested time split: Level 1: 10 min · Level 2: 15 min · Level 3: 30 min · Level 4: 35 min.

---

## Level 1: basic files

- `add_file(name, size) -> bool`
  Add a file. Return `False` if a file with that name already exists, else `True`.

- `get_file_size(name) -> int | None`
  Return the size, or `None` if the file does not exist.

- `delete_file(name) -> int | None`
  Delete the file and return its size, or `None` if it does not exist.

Run: `pytest 03_file_storage/test_level1.py`

---

## Level 2: largest files

- `get_n_largest(prefix, n) -> list[str]`
  Return the `n` largest files whose name starts with `prefix`, as `"name(size)"`.
  Sort by size, descending; break ties by name, ascending. Return `[]` if none match.

Run: `pytest 03_file_storage/test_level2.py`

---

## Level 3: users and capacity

There is now a special user `"admin"` with unlimited capacity, which exists from the start.
Files added with `add_file` belong to `"admin"`.

- `add_user(user_id, capacity) -> bool`
  Create a user who can store at most `capacity` in total file size.
  Return `False` if the user already exists (including `"admin"`).

- `add_file_by(user_id, name, size) -> int | None`
  Add a file owned by `user_id`. Return the user's **remaining capacity** after adding it.
  Return `None` (and add nothing) if the user does not exist, the name is taken, or the file would
  exceed the user's capacity. For `"admin"`, add the file and return `None` (unlimited capacity).

- `merge_user(user_id_1, user_id_2) -> int | None`
  Move all of user 2's files to user 1, add user 2's capacity to user 1's, and delete user 2.
  Return user 1's remaining capacity. Return `None` if the ids are equal, either user does not
  exist, or either is `"admin"`.

Deleting a file frees its owner's capacity.

Run: `pytest 03_file_storage/test_level3.py`

---

## Level 4: backups

- `backup_user(user_id) -> int | None`
  Save a copy of the user's current files (names and sizes), replacing any earlier backup for
  that user. Return the number of files saved. Return `None` if the user does not exist or is `"admin"`.

- `restore_user(user_id) -> int | None`
  Delete all of the user's current files, then restore the files from their latest backup.
  A backed-up file is **not** restored if its name is now used by another user's file.
  Return the number of files restored (0 if there was no backup). Return `None` if the user
  does not exist or is `"admin"`. Capacity is not checked on restore.

When users are merged, user 2's backup is discarded; user 1's backup is kept unchanged.

Run: `pytest 03_file_storage/test_level4.py`
