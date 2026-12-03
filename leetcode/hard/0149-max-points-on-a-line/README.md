# Q3. Max Points on a Line

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an array of `points` where `points[i] = [xi, yi]` represents a point on the  **X-Y**  plane, return  *the maximum number of points that lie on the same straight line*.

 

Original
Python3
 **Example 1:** 

```
Input: points = [[1,1],[2,2],[3,3]]
Output: 3

```

 **Example 2:** 

```
Input: points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
Output: 4

```

 

 **Constraints:** 

- 1 <= points.length <= 300
- points[i].length == 2
- -104 <= xi, yi <= 104
- All the points are unique.

## Solution

**Language:** Python  
**Runtime:** 25 ms (beats 63.05%)  
**Memory:** 19.2 MB (beats 63.91%)  
**Submitted:** 2026-12-03T07:01:24.304Z  

```py
from collections import defaultdict
from math import gcd


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n

        ans = 2

        for i in range(n):
            x1, y1 = points[i]
            slopes = defaultdict(int)
            local_max = 0

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dy = y2 - y1
                dx = x2 - x1

                if dx == 0:
                    slope = (1, 0)
                elif dy == 0:
                    slope = (0, 1)
                else:
                    g = gcd(abs(dy), abs(dx))
                    dy //= g
                    dx //= g
                    if dx < 0:
                        dy, dx = -dy, -dx
                    slope = (dy, dx)

                slopes[slope] += 1
                if slopes[slope] > local_max:
                    local_max = slopes[slope]

            if local_max + 1 > ans:
                ans = local_max + 1

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/max-points-on-a-line/)