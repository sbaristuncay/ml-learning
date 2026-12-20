"""Reference solution for 02_database. Look at this only AFTER a timed attempt."""


class Database:
    def __init__(self):
        # key -> field -> (value, expires_at or None)
        self.data = {}
        self.backups = []   # list of (timestamp, snapshot); snapshot stores remaining ttl

    # ---------- helpers ----------
    def _alive(self, entry, timestamp):
        value, expires_at = entry
        return expires_at is None or timestamp < expires_at

    def _get_entry(self, timestamp, key, field):
        entry = self.data.get(key, {}).get(field)
        if entry is None or not self._alive(entry, timestamp):
            return None
        return entry

    def _live_fields(self, timestamp, key):
        fields = self.data.get(key, {})
        return {f: e for f, e in fields.items() if self._alive(e, timestamp)}

    # ---------- level 1 ----------
    def set(self, timestamp, key, field, value):
        self.data.setdefault(key, {})[field] = (value, None)

    def get(self, timestamp, key, field):
        entry = self._get_entry(timestamp, key, field)
        return None if entry is None else entry[0]

    def compare_and_set(self, timestamp, key, field, expected_value, new_value):
        entry = self._get_entry(timestamp, key, field)
        if entry is None or entry[0] != expected_value:
            return False
        self.data[key][field] = (new_value, None)
        return True

    def compare_and_delete(self, timestamp, key, field, expected_value):
        entry = self._get_entry(timestamp, key, field)
        if entry is None or entry[0] != expected_value:
            return False
        del self.data[key][field]
        return True

    # ---------- level 2 ----------
    def scan(self, timestamp, key):
        return self.scan_by_prefix(timestamp, key, "")

    def scan_by_prefix(self, timestamp, key, prefix):
        live = self._live_fields(timestamp, key)
        return [f"{f}({live[f][0]})" for f in sorted(live) if f.startswith(prefix)]

    # ---------- level 3 ----------
    def set_with_ttl(self, timestamp, key, field, value, ttl):
        self.data.setdefault(key, {})[field] = (value, timestamp + ttl)

    def compare_and_set_with_ttl(self, timestamp, key, field, expected_value, new_value, ttl):
        entry = self._get_entry(timestamp, key, field)
        if entry is None or entry[0] != expected_value:
            return False
        self.data[key][field] = (new_value, timestamp + ttl)
        return True

    # ---------- level 4 ----------
    def backup(self, timestamp):
        snapshot = {}
        for key in self.data:
            live = self._live_fields(timestamp, key)
            if live:
                snapshot[key] = {
                    f: (v, None if exp is None else exp - timestamp)
                    for f, (v, exp) in live.items()
                }
        self.backups.append((timestamp, snapshot))
        return len(snapshot)

    def restore(self, timestamp, timestamp_to_restore):
        chosen = None
        for t, snap in self.backups:
            if t <= timestamp_to_restore:
                chosen = snap
        if chosen is None:
            return
        self.data = {
            key: {f: (v, None if rem is None else timestamp + rem)
                  for f, (v, rem) in fields.items()}
            for key, fields in chosen.items()
        }
