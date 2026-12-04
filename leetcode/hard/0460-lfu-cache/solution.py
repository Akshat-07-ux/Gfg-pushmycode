class _Entry:
    def __init__(self, key: int = 0, val: int = 0, freq: int = 1):
        self.key = key
        self.val = val
        self.freq = freq
        self.prev: "_Entry | None" = None
        self.next: "_Entry | None" = None


class _FreqList:
    def __init__(self):
        self.head = _Entry()
        self.tail = _Entry()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def push_front(self, node: _Entry) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node: _Entry) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def pop_lru(self) -> _Entry | None:
        if self.size == 0:
            return None
        victim = self.tail.prev
        self.remove(victim)
        return victim


class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.min_freq = 0
        self.key_map: dict[int, _Entry] = {}
        self.freq_map: dict[int, _FreqList] = {}

    def _promote(self, node: _Entry) -> None:
        old_freq = node.freq
        bucket = self.freq_map[old_freq]
        bucket.remove(node)

        if bucket.size == 0:
            del self.freq_map[old_freq]
            if self.min_freq == old_freq:
                self.min_freq += 1

        node.freq = old_freq + 1
        next_bucket = self.freq_map.setdefault(node.freq, _FreqList())
        next_bucket.push_front(node)

    def get(self, key: int) -> int:
        node = self.key_map.get(key)
        if node is None:
            return -1
        self._promote(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.cap <= 0:
            return

        node = self.key_map.get(key)
        if node is not None:
            node.val = value
            self._promote(node)
            return

        if len(self.key_map) == self.cap:
            evict_bucket = self.freq_map[self.min_freq]
            evicted = evict_bucket.pop_lru()
            if evict_bucket.size == 0:
                del self.freq_map[self.min_freq]
            if evicted is not None:
                del self.key_map[evicted.key]

        fresh = _Entry(key, value, freq=1)
        self.key_map[key] = fresh
        self.freq_map.setdefault(1, _FreqList()).push_front(fresh)
        self.min_freq = 1