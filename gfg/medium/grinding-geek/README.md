# Complete Maximum Courses

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

GeeksforGeeks has introduced a special offer where a refund of 90% of the course cost is given if the course is completed as per the offer conditions.

The offer is valid for n days, and a new course is available each day. Given the initial amount  **total** and an array  **cost[]**, where cost[i] is the cost of the course available on the ith day, find the maximum number of courses Geek can complete.

- Geek completes a course on the same day it is purchased.
- After completing a course, he receives floor(90% of cost[i]) as a refund.
- Geek can buy only the course available on that particular day.

 **Examples:** 

```
Input: total = 10, cost = [10, 9]
Output: 2
Explanation: Geek can buy the first course for 10 amount, complete it on the same date and redeem 9 back. Next, he can buy and complete the 2nd course too.
```

```
Input: total = 10, cost = [10, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
Output: 10
Explanation: Geek buys the first course for 10 and receives a refund of 9. He then uses the refund to buy and complete 9 of the remaining courses, each costing 1. Thus, he completes a total of 10 courses.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T06:04:26.181Z  

```py
class Solution:
    def maxCourses(self, total: int, cost: list[int]) -> int:
        dp = [0] * (total + 1)

        for c in reversed(cost):
            refund = (c * 9) // 10
            net = c - refund
            cur = dp[:]
            for cash in range(c, total + 1):
                cand = 1 + dp[cash - net]
                if cand > cur[cash]:
                    cur[cash] = cand
            dp = cur

        return dp[total]

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/grinding-geek/1)