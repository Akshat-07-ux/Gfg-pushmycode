# Max Profit Non-Overlapping Intervals

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a 2D array **intervals[][]**, where each interval is represented as **[s, e, p]** denoting the **start** time s, **end** time e, and **profit** p, find the maximum total profit that can be obtained by selecting a subset of non-overlapping intervals.

Two intervals are non-overlapping if the end time of one interval is less than or equal to the start time of the other.

 **Examples :** 

```
Input: intervals[][] = [[1, 2, 4], [1, 5, 7], [2, 4, 4]]
Output: 8
Explanation: One can choose intervals [1, 2, 4] and [2, 4, 4] for a profit of 8.
``` ```
Input: intervals[][] = [[1, 4, 4],[2, 3, 7], [2, 3, 4]]
Output: 7
Explanation: One can choose interval [2, 3, 7] for a profit of 7.
```

## Solution

**Language:** Python  
**Runtime:** 0.21 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T04:52:20.028Z  

```py
from bisect import bisect_right
class Solution:
    def maxProfit(self, intervals):
        # code here
        intervals.sort(key=lambda x: x[1])
        
        ends = [x[1] for x in intervals]
        
        n = len(intervals)
        dp = [0] * (n + 1)
        
        for i in range(n):
            s, e, p = intervals[i]
            prev = bisect_right(ends, s)
            dp[i + 1] = max(dp[i], dp[prev] + p)
            
        return dp[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-profit-by-choosing-a-subset-of-intervals--170645/1)