class _Node:

    def __init__(self, count: int):
        self.count = count
        self.keys: set[str] = set()
        self.prev: _Node | None = None
        self.next: _Node | None = None


class AllOne:

    def __init__(self):
        self.head = _Node(0)
        self.tail = _Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.key_node: dict[str, _Node] = {}

    def _insert_after(self, anchor: _Node, count: int) -> _Node:
        node = _Node(count)
        nxt = anchor.next
        node.prev = anchor
        node.next = nxt
        anchor.next = node
        nxt.prev = node
        return node

    def _remove_node(self, node: _Node) -> None:
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    def inc(self, key: str) -> None:
        if key not in self.key_node:
            target = self.head.next
            if target is self.tail or target.count > 1:
                target = self._insert_after(self.head, 1)
            target.keys.add(key)
            self.key_node[key] = target
            return

        cur = self.key_node[key]
        new_count = cur.count + 1
        target = cur.next
        if target is self.tail or target.count > new_count:
            target = self._insert_after(cur, new_count)

        target.keys.add(key)
        self.key_node[key] = target

        cur.keys.remove(key)
        if not cur.keys:
            self._remove_node(cur)

    def dec(self, key: str) -> None:
        cur = self.key_node[key]
        cur.keys.remove(key)

        if cur.count == 1:
            del self.key_node[key]
        else:
            new_count = cur.count - 1
            target = cur.prev
            if target is self.head or target.count < new_count:
                target = self._insert_after(cur.prev, new_count)
            target.keys.add(key)
            self.key_node[key] = target

        if not cur.keys:
            self._remove_node(cur)

    def getMaxKey(self) -> str:
        if self.tail.prev is self.head:
            return ""
        return next(iter(self.tail.prev.keys))

    def getMinKey(self) -> str:
        if self.head.next is self.tail:
            return ""
        return next(iter(self.head.next.keys))


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()