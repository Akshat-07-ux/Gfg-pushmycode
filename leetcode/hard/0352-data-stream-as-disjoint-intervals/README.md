# Q3. Data Stream as Disjoint Intervals

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a data stream input of non-negative integers `a1, a2,..., an`, summarize the numbers seen so far as a list of disjoint intervals.

Implement the `SummaryRanges` class:

- SummaryRanges() Initializes the object with an empty stream.
- void addNum(int value) Adds the integer value to the stream.
- int[][] getIntervals() Returns a summary of the integers in the stream currently as a list of disjoint intervals [starti, endi]. The answer should be sorted by starti.

 

 **Example 1:** 

```
Input
["SummaryRanges", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals"]
[[], [1], [], [3], [], [7], [], [2], [], [6], []]
Output
[null, null, [[1, 1]], null, [[1, 1], [3, 3]], null, [[1, 1], [3, 3], [7, 7]], null, [[1, 3], [7, 7]], null, [[1, 3], [6, 7]]]

Explanation
SummaryRanges summaryRanges = new SummaryRanges();
summaryRanges.addNum(1);      // arr = [1]
summaryRanges.getIntervals(); // return [[1, 1]]
summaryRanges.addNum(3);      // arr = [1, 3]
summaryRanges.getIntervals(); // return [[1, 1], [3, 3]]
summaryRanges.addNum(7);      // arr = [1, 3, 7]
summaryRanges.getIntervals(); // return [[1, 1], [3, 3], [7, 7]]
summaryRanges.addNum(2);      // arr = [1, 2, 3, 7]
summaryRanges.getIntervals(); // return [[1, 3], [7, 7]]
summaryRanges.addNum(6);      // arr = [1, 2, 3, 6, 7]
summaryRanges.getIntervals(); // return [[1, 3], [6, 7]]

```

 

 **Constraints:** 

- 0 <= value <= 104
- At most 3 * 104 calls will be made to addNum and getIntervals.
- At most 102 calls will be made to getIntervals.

 

 **Follow up:**  What if there are lots of merges and the number of disjoint intervals is small compared to the size of the data stream?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.5 MB (beats 12.06%)  
**Submitted:** 2026-12-04T15:54:46.207Z  

```py
import bisect


class SummaryRanges:

    def __init__(self):
        self.intervals: list[list[int]] = []

    def addNum(self, value: int) -> None:
        n = len(self.intervals)
        if n == 0:
            self.intervals.append([value, value])
            return

        # Find the first interval with start > value
        starts = [iv[0] for iv in self.intervals]
        idx = bisect.bisect_right(starts, value)

        left_merges = idx > 0 and self.intervals[idx - 1][1] + 1 >= value
        right_merges = idx < n and self.intervals[idx][0] - 1 <= value

        if left_merges and right_merges:
            self.intervals[idx - 1][1] = self.intervals[idx][1]
            self.intervals.pop(idx)
        elif left_merges:
            self.intervals[idx - 1][1] = max(self.intervals[idx - 1][1], value)
        elif right_merges:
            self.intervals[idx][0] = min(self.intervals[idx][0], value)
        else:
            self.intervals.insert(idx, [value, value])

    def getIntervals(self) -> list[list[int]]:
        return self.intervals


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()
```

---

[View on LeetCode](https://leetcode.com/problems/data-stream-as-disjoint-intervals/)