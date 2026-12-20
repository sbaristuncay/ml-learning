# Problem 1: Banking system (4 levels, 90 minutes)

Implement the class `Bank` in `solution.py`. Every method receives a `timestamp`
(an integer). Timestamps in a test always increase from one call to the next.
All amounts are positive integers.

Only read the next level once you have passed the tests for the current one.
That is how the real format works: the spec grows, and your design has to survive it.

Suggested time split: Level 1: 15 min · Level 2: 15 min · Level 3: 30 min · Level 4: 30 min.

---

## Level 1: accounts, deposits, transfers

- `create_account(timestamp, account_id) -> bool`
  Create a new account with balance 0. Return `False` if the account already exists, else `True`.

- `deposit(timestamp, account_id, amount) -> int | None`
  Add `amount` to the account. Return the new balance, or `None` if the account does not exist.

- `transfer(timestamp, source_id, target_id, amount) -> int | None`
  Move `amount` from source to target. Return the **source's** new balance.
  Return `None` (and change nothing) if either account does not exist, if source and target are
  the same account, or if the source has less than `amount`.

Run: `pytest 01_bank/test_level1.py`

---

## Level 2: ranking

- `top_spenders(timestamp, n) -> list[str]`
  Return the top `n` accounts by **total outgoing money** (the sum of all successful transfers
  sent so far). Format each entry as `"account_id(total)"`, for example `"acc2(300)"`.
  Sort by total, descending. Break ties by `account_id`, ascending (alphabetical).
  If there are fewer than `n` accounts, return all of them. Accounts with 0 outgoing are included.

Run: `pytest 01_bank/test_level2.py`

---

## Level 3: scheduled payments

- `schedule_payment(timestamp, account_id, amount, delay) -> str | None`
  Schedule a withdrawal of `amount` to happen at `timestamp + delay`. Return a payment id:
  `"payment1"` for the first payment scheduled in the whole bank, `"payment2"` for the second, and so on.
  Return `None` if the account does not exist (no id is used up).

- `cancel_payment(timestamp, account_id, payment_id) -> bool`
  Cancel a payment that has not executed yet. Return `False` if the payment does not exist,
  has already executed (or been skipped, or cancelled), or belongs to a different account.

Rules for execution:
- At the **start** of every method call, first execute all pending payments whose execution time
  is `<= timestamp`, in order of execution time, then in the order they were scheduled.
  So a payment due at time 10 runs before any operation at time 10.
- If the account has less than `amount` at execution time, the payment is **skipped** (balance unchanged, no error).
- Executed payments count towards outgoing money in `top_spenders`.

Run: `pytest 01_bank/test_level3.py`

---

## Level 4: merging and history

- `merge_accounts(timestamp, account_id_1, account_id_2) -> bool`
  Merge account 2 into account 1. Account 1 gains account 2's balance and its outgoing total.
  Pending payments of account 2 now belong to account 1 (they keep their ids and times;
  `cancel_payment` must now be called with `account_id_1`). Account 2 stops existing.
  Return `False` if the ids are equal or either account does not exist.

- `get_balance(timestamp, account_id, time_at) -> int | None`
  Return the balance the account had at time `time_at` (`time_at <= timestamp`), i.e. after all
  operations with timestamp `<= time_at` were applied.
  Return `None` if the account did not exist at `time_at`: before it was created, or at or after
  the moment it was merged away. A merged-away account still answers for times before the merge.

You may assume an account id is never re-created after being merged away.

Run: `pytest 01_bank/test_level4.py`
