# Q1. Range Module

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

A Range Module is a module that tracks ranges of numbers. Design a data structure to track the ranges represented as  **half-open intervals**  and query about them.

A  **half-open interval**  `[left, right)` denotes all the real numbers `x` where `left <= x < right`.

Implement the `RangeModule` class:

- RangeModule() Initializes the object of the data structure.
- void addRange(int left, int right) Adds the half-open interval [left, right), tracking every real number in that interval. Adding an interval that partially overlaps with currently tracked numbers should add any numbers in the interval [left, right) that are not already tracked.
- boolean queryRange(int left, int right) Returns true if every real number in the interval [left, right) is currently being tracked, and false otherwise.
- void removeRange(int left, int right) Stops tracking every real number currently being tracked in the half-open interval [left, right).

 

 **Example 1:** 

```
Input
["RangeModule", "addRange", "removeRange", "queryRange", "queryRange", "queryRange"]
[[], [10, 20], [14, 16], [10, 14], [13, 15], [16, 17]]
Output
[null, null, null, true, false, true]

Explanation
RangeModule rangeModule = new RangeModule();
rangeModule.addRange(10, 20);
rangeModule.removeRange(14, 16);
rangeModule.queryRange(10, 14); // return True,(Every number in [10, 14) is being tracked)
rangeModule.queryRange(13, 15); // return False,(Numbers like 14, 14.03, 14.17 in [13, 15) are not being tracked)
rangeModule.queryRange(16, 17); // return True, (The number 16 in [16, 17) is still being tracked, despite the remove operation)

```

 

 **Constraints:** 

- 1 <= left < right <= 109
- At most 104 calls will be made to addRange, queryRange, and removeRange.

## Solution

**Language:** Python  
**Runtime:** 117 ms (beats 74.84%)  
**Memory:** 24.3 MB (beats 72.97%)  
**Submitted:** 2026-12-05T04:58:55.986Z  

```py
from bisect import bisect_left, bisect_right


class RangeModule:

    def __init__(self):
        self.starts = []
        self.ends = []

    def addRange(self, left: int, right: int) -> None:
        lo = bisect_left(self.ends, left)
        hi = bisect_right(self.starts, right)

        new_left = min(left, self.starts[lo]) if lo < hi else left
        new_right = max(right, self.ends[hi - 1]) if lo < hi else right

        self.starts[lo:hi] = [new_left]
        self.ends[lo:hi] = [new_right]

    def queryRange(self, left: int, right: int) -> bool:
        idx = bisect_right(self.starts, left) - 1
        return idx >= 0 and self.ends[idx] >= right

    def removeRange(self, left: int, right: int) -> None:
        lo = bisect_right(self.ends, left)
        hi = bisect_left(self.starts, right)
        if lo >= hi:
            return

        rep_starts = []
        rep_ends = []

        if self.starts[lo] < left:
            rep_starts.append(self.starts[lo])
            rep_ends.append(left)

        if self.ends[hi - 1] > right:
            rep_starts.append(right)
            rep_ends.append(self.ends[hi - 1])

        self.starts[lo:hi] = rep_starts
        self.ends[lo:hi] = rep_ends
```

---

[View on LeetCode](https://leetcode.com/problems/range-module/)