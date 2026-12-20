"""Reference solution for 03_file_storage. Look at this only AFTER a timed attempt."""

ADMIN = "admin"


class FileStorage:
    def __init__(self):
        self.files = {}                 # name -> (size, owner)
        self.capacity = {ADMIN: None}   # user -> capacity (None = unlimited)
        self.backups = {}               # user -> {name: size}

    # ---------- helpers ----------
    def _used(self, user_id):
        return sum(size for size, owner in self.files.values() if owner == user_id)

    def _remaining(self, user_id):
        return self.capacity[user_id] - self._used(user_id)

    # ---------- level 1 ----------
    def add_file(self, name, size):
        if name in self.files:
            return False
        self.files[name] = (size, ADMIN)
        return True

    def get_file_size(self, name):
        entry = self.files.get(name)
        return None if entry is None else entry[0]

    def delete_file(self, name):
        entry = self.files.pop(name, None)
        return None if entry is None else entry[0]

    # ---------- level 2 ----------
    def get_n_largest(self, prefix, n):
        matching = [(name, size) for name, (size, _) in self.files.items()
                    if name.startswith(prefix)]
        matching.sort(key=lambda item: (-item[1], item[0]))
        return [f"{name}({size})" for name, size in matching[:n]]

    # ---------- level 3 ----------
    def add_user(self, user_id, capacity):
        if user_id in self.capacity:
            return False
        self.capacity[user_id] = capacity
        return True

    def add_file_by(self, user_id, name, size):
        if user_id not in self.capacity or name in self.files:
            return None
        if user_id == ADMIN:
            self.files[name] = (size, ADMIN)
            return None
        if self._remaining(user_id) < size:
            return None
        self.files[name] = (size, user_id)
        return self._remaining(user_id)

    def merge_user(self, user_id_1, user_id_2):
        if user_id_1 == user_id_2:
            return None
        for u in (user_id_1, user_id_2):
            if u not in self.capacity or u == ADMIN:
                return None
        for name, (size, owner) in list(self.files.items()):
            if owner == user_id_2:
                self.files[name] = (size, user_id_1)
        self.capacity[user_id_1] += self.capacity[user_id_2]
        del self.capacity[user_id_2]
        self.backups.pop(user_id_2, None)
        return self._remaining(user_id_1)

    # ---------- level 4 ----------
    def backup_user(self, user_id):
        if user_id not in self.capacity or user_id == ADMIN:
            return None
        snapshot = {name: size for name, (size, owner) in self.files.items()
                    if owner == user_id}
        self.backups[user_id] = snapshot
        return len(snapshot)

    def restore_user(self, user_id):
        if user_id not in self.capacity or user_id == ADMIN:
            return None
        for name in [n for n, (_, owner) in self.files.items() if owner == user_id]:
            del self.files[name]
        restored = 0
        for name, size in sorted(self.backups.get(user_id, {}).items()):
            if name in self.files:
                continue
            self.files[name] = (size, user_id)
            restored += 1
        return restored
