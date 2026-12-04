# Q2. LFU Cache

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Design and implement a data structure for a Least Frequently Used (LFU) cache.

Implement the `LFUCache` class:

- LFUCache(int capacity) Initializes the object with the capacity of the data structure.
- int get(int key) Gets the value of the key if the key exists in the cache. Otherwise, returns -1.
- void put(int key, int value) Update the value of the key if present, or inserts the key if not already present. When the cache reaches its capacity, it should invalidate and remove the least frequently used key before inserting a new item. For this problem, when there is a tie (i.e., two or more keys with the same frequency), the least recently used key would be invalidated.

To determine the least frequently used key, a  **use counter**  is maintained for each key in the cache. The key with the smallest  **use counter**  is the least frequently used key.

When a key is first inserted into the cache, its  **use counter**  is set to `1` (due to the `put` operation). The  **use counter**  for a key in the cache is incremented either a `get` or `put` operation is called on it.

The functions `get` and `put` must each run in `O(1)` average time complexity.

 

 **Example 1:** 

```
Input
["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
Output
[null, null, null, 1, null, -1, 3, null, -1, 3, 4]

Explanation
// cnt(x) = the use counter for key x
// cache=[] will show the last used order for tiebreakers (leftmost element is  most recent)
LFUCache lfu = new LFUCache(2);
lfu.put(1, 1);   // cache=[1,_], cnt(1)=1
lfu.put(2, 2);   // cache=[2,1], cnt(2)=1, cnt(1)=1
lfu.get(1);      // return 1
                 // cache=[1,2], cnt(2)=1, cnt(1)=2
lfu.put(3, 3);   // 2 is the LFU key because cnt(2)=1 is the smallest, invalidate 2.
                 // cache=[3,1], cnt(3)=1, cnt(1)=2
lfu.get(2);      // return -1 (not found)
lfu.get(3);      // return 3
                 // cache=[3,1], cnt(3)=2, cnt(1)=2
lfu.put(4, 4);   // Both 1 and 3 have the same cnt, but 1 is LRU, invalidate 1.
                 // cache=[4,3], cnt(4)=1, cnt(3)=2
lfu.get(1);      // return -1 (not found)
lfu.get(3);      // return 3
                 // cache=[3,4], cnt(4)=1, cnt(3)=3
lfu.get(4);      // return 4
                 // cache=[4,3], cnt(4)=2, cnt(3)=3

```

 

 **Constraints:** 

- 1 <= capacity <= 104
- 0 <= key <= 105
- 0 <= value <= 109
- At most 2 * 105 calls will be made to get and put.

## Solution

**Language:** Python  
**Runtime:** 405 ms (beats 6.77%)  
**Memory:** 92.2 MB (beats 5.69%)  
**Submitted:** 2026-12-04T07:10:41.994Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/lfu-cache/)