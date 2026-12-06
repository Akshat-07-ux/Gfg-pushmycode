# Optimal Walk

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a point  **(n, 0)**  on the x-axis, you are standing at the origin  **(0, 0)**  and can move only on the x-axis. If you are currently at  **(x, 0)**, in one operation you can:

- Move one step forward to (x + 1, 0) with cost a.
- Move one step backward to (x - 1, 0) with cost a.
- Jump to (2 * x, 0) with cost b.

Find the minimum cost required to reach  **(n, 0)**  from  **(0, 0)**.

 **Examples:** 

```
Input: n = 7, a = 1, b = 100
Output: 7
Explanation: The minimum cost is obtained by moving forward one unit at each step. Total cost = 7 * 1 = 7.
```

```
Input: n = 8, a = 2, b = 4
Output: 12
Explanation: One optimal path is 0 -> 1 -> 2 -> 3 -> 4 -> 8. Total cost = 2 + 2 + 2 + 2 + 4 = 12.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T09:41:42.521Z  

```py
class Solution:
    def optimalWalk(self, n, a, b):
        # code here
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i - 1] + a
            if i % 2 == 0:
                dp[i] = min(dp[i], dp[i // 2] + b)
            else:
                dp[i] = min(dp[i], dp[(i + 1) // 2] + b + a)
        return dp[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/optimal-walk3752/1)