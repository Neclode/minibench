from collections import OrderedDict
import time


class TTLCache:
    def __init__(self, max_size=128, clock=None):
        self.max_size = max_size
        self._clock = clock or time.monotonic
        self._data = OrderedDict()

    def get(self, key, default=None):
        item = self._data.get(key)
        if item is None:
            return default
        value, expires_at = item
        if expires_at is not None and self._clock() >= expires_at:
            del self._data[key]
            return default
        self._data.move_to_end(key)
        return value

    def set(self, key, value, ttl=None):
        expires_at = None if ttl is None else self._clock() + ttl
        if key in self._data:
            del self._data[key]
        self._data[key] = (value, expires_at)
        while len(self._data) > self.max_size:
            self._data.popitem(last=False)

