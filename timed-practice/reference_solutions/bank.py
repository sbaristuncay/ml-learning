"""Reference solution for 01_bank. Look at this only AFTER a timed attempt."""


class Bank:
    def __init__(self):
        self.balances = {}          # account_id -> current balance
        self.outgoing = {}          # account_id -> total money sent out
        self.history = {}           # account_id -> list of (timestamp, balance)
        self.created_at = {}        # account_id -> creation timestamp
        self.removed_at = {}        # account_id -> timestamp it was merged away
        self.payments = {}          # payment_id -> dict
        self.payment_counter = 0

    # ---------- helpers ----------
    def _exists(self, account_id):
        return account_id in self.balances

    def _record(self, timestamp, account_id):
        self.history[account_id].append((timestamp, self.balances[account_id]))

    def _process_payments(self, timestamp):
        due = [p for p in self.payments.values()
               if p["status"] == "pending" and p["execute_at"] <= timestamp]
        due.sort(key=lambda p: (p["execute_at"], p["order"]))
        for p in due:
            acc = p["account_id"]
            if self._exists(acc) and self.balances[acc] >= p["amount"]:
                self.balances[acc] -= p["amount"]
                self.outgoing[acc] += p["amount"]
                self._record(p["execute_at"], acc)
                p["status"] = "done"
            else:
                p["status"] = "skipped"

    # ---------- level 1 ----------
    def create_account(self, timestamp, account_id):
        self._process_payments(timestamp)
        if self._exists(account_id):
            return False
        self.balances[account_id] = 0
        self.outgoing[account_id] = 0
        self.history[account_id] = [(timestamp, 0)]
        self.created_at[account_id] = timestamp
        self.removed_at.pop(account_id, None)
        return True

    def deposit(self, timestamp, account_id, amount):
        self._process_payments(timestamp)
        if not self._exists(account_id):
            return None
        self.balances[account_id] += amount
        self._record(timestamp, account_id)
        return self.balances[account_id]

    def transfer(self, timestamp, source_id, target_id, amount):
        self._process_payments(timestamp)
        if source_id == target_id:
            return None
        if not self._exists(source_id) or not self._exists(target_id):
            return None
        if self.balances[source_id] < amount:
            return None
        self.balances[source_id] -= amount
        self.balances[target_id] += amount
        self.outgoing[source_id] += amount
        self._record(timestamp, source_id)
        self._record(timestamp, target_id)
        return self.balances[source_id]

    # ---------- level 2 ----------
    def top_spenders(self, timestamp, n):
        self._process_payments(timestamp)
        ranked = sorted(self.balances, key=lambda a: (-self.outgoing[a], a))
        return [f"{a}({self.outgoing[a]})" for a in ranked[:n]]

    # ---------- level 3 ----------
    def schedule_payment(self, timestamp, account_id, amount, delay):
        self._process_payments(timestamp)
        if not self._exists(account_id):
            return None
        self.payment_counter += 1
        pid = f"payment{self.payment_counter}"
        self.payments[pid] = {
            "account_id": account_id,
            "amount": amount,
            "execute_at": timestamp + delay,
            "order": self.payment_counter,
            "status": "pending",
        }
        return pid

    def cancel_payment(self, timestamp, account_id, payment_id):
        self._process_payments(timestamp)
        p = self.payments.get(payment_id)
        if p is None or p["status"] != "pending" or p["account_id"] != account_id:
            return False
        p["status"] = "cancelled"
        return True

    # ---------- level 4 ----------
    def merge_accounts(self, timestamp, account_id_1, account_id_2):
        self._process_payments(timestamp)
        if account_id_1 == account_id_2:
            return False
        if not self._exists(account_id_1) or not self._exists(account_id_2):
            return False
        self.balances[account_id_1] += self.balances[account_id_2]
        self.outgoing[account_id_1] += self.outgoing[account_id_2]
        for p in self.payments.values():
            if p["status"] == "pending" and p["account_id"] == account_id_2:
                p["account_id"] = account_id_1
        self._record(timestamp, account_id_1)
        del self.balances[account_id_2]
        del self.outgoing[account_id_2]
        self.removed_at[account_id_2] = timestamp
        return True

    def get_balance(self, timestamp, account_id, time_at):
        self._process_payments(timestamp)
        if account_id not in self.history:
            return None
        if time_at < self.created_at[account_id]:
            return None
        removed = self.removed_at.get(account_id)
        if removed is not None and time_at >= removed:
            return None
        balance = None
        for t, b in self.history[account_id]:
            if t <= time_at:
                balance = b
            else:
                break
        return balance
