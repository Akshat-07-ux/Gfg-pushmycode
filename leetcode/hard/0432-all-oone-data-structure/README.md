# Q3. All O`one Data Structure

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Design a data structure to store the strings' count with the ability to return the strings with minimum and maximum counts.

Implement the `AllOne` class:

- AllOne() Initializes the object of the data structure.
- inc(String key) Increments the count of the string key by 1. If key does not exist in the data structure, insert it with count 1.
- dec(String key) Decrements the count of the string key by 1. If the count of key is 0 after the decrement, remove it from the data structure. It is guaranteed that key exists in the data structure before the decrement.
- getMaxKey() Returns one of the keys with the maximal count. If no element exists, return an empty string "".
- getMinKey() Returns one of the keys with the minimum count. If no element exists, return an empty string "".

 **Note**  that each function must run in `O(1)` average time complexity.

 

 **Example 1:** 

```
Input
["AllOne", "inc", "inc", "getMaxKey", "getMinKey", "inc", "getMaxKey", "getMinKey"]
[[], ["hello"], ["hello"], [], [], ["leet"], [], []]
Output
[null, null, null, "hello", "hello", null, "hello", "leet"]

Explanation
AllOne allOne = new AllOne();
allOne.inc("hello");
allOne.inc("hello");
allOne.getMaxKey(); // return "hello"
allOne.getMinKey(); // return "hello"
allOne.inc("leet");
allOne.getMaxKey(); // return "hello"
allOne.getMinKey(); // return "leet"

```

 

 **Constraints:** 

- 1 <= key.length <= 10
- key consists of lowercase English letters.
- It is guaranteed that for each call to dec, key is existing in the data structure.
- At most 5 * 104 calls will be made to inc, dec, getMaxKey, and getMinKey.

## Solution

**Language:** Python  
**Runtime:** 140 ms (beats 28.65%)  
**Memory:** 34.4 MB (beats 93.59%)  
**Submitted:** 2026-12-04T16:12:45.268Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/all-oone-data-structure/)