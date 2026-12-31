# Triangle Path Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a 2d array **triangle[][]** representing a triangle of numbers, where the ith row contains i elements. Return the minimum path sum to reach from top to bottom.

For each step, you may move to an adjacent number of the row below. More formally, if you are on index i on the current row, you may move to either index i or index i + 1 on the next row.

 **Examples:** 

```
Input: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
Output: 11
Explanation:
     2
   3 4
  6 5 7
 4 1 8 3
The minimum path sum from top to bottom is 2 + 3 + 5 + 1 = 11.
``` ```
Input: triangle = [[10]]
Output: 10
```

## Solution

**Language:** Python  
**Runtime:** 0.07 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T06:22:16.288Z  

```py
class Solution:
    def minSumPath(self, triangle):
        # Code here
        dp = triangle[-1][:]
        
        for r in range(len(triangle) - 2, -1, -1):
            for c in range(len(triangle[r])):
                dp[c] = triangle[r][c] + min(dp[c], dp[c + 1])
                
        return dp[0]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/triangle-path-sum/1)