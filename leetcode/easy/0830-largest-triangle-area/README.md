# Q2. Largest Triangle Area

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array of points on the  **X-Y**  plane `points` where `points[i] = [xi, yi]`, return  *the area of the largest triangle that can be formed by any three different points*. Answers within `10-5` of the actual answer will be accepted.

 

Original
Python3
 **Example 1:** 

```
Input: points = [[0,0],[0,1],[1,0],[0,2],[2,0]]
Output: 2.00000
Explanation: The five points are shown in the above figure. The red triangle is the largest.

```

 **Example 2:** 

```
Input: points = [[1,0],[0,0],[0,1]]
Output: 0.50000

```

 

 **Constraints:** 

- 3 <= points.length <= 50
- -50 <= xi, yi <= 50
- All the given points are unique.

## Solution

**Language:** Python  
**Runtime:** 30 ms (beats 93.77%)  
**Memory:** 19.3 MB (beats 67.64%)  
**Submitted:** 2026-12-03T07:00:02.263Z  

```py
class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:

        n = len(points)
        best = 0.0

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]

                for k in range(j + 1, n):
                    x3, y3 = points[k]
                    area = 0.5 * abs(
                        x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
                    )
                    if area > best:
                        best = area

        return best
        
```

---

[View on LeetCode](https://leetcode.com/problems/largest-triangle-area/)