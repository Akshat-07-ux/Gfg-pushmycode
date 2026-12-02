# Max Sum in a Matrix without Adjacent

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a rectangular grid  **mat[][]**. Find out the maximum sum such that no two chosen numbers are adjacent, vertically, diagonally or horizontally.

 **Examples:** 

```
Input: mat = [[1, 4, 5], [2, 0, 0]]
Output: 7
Explanation: Optimal choice is (2, 5).
```

```
Input: mat = [[1, 2], [3, 4]]
Output: 4
Explanation: Optimal choice is (4).
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T07:34:11.799Z  

```py
class Solution:
    def maxSum(self, mat: list[list[int]]) -> int:
        # code here
        if not mat or not mat[0]:
            return 0
            
        rows, cols = len(mat), len(mat[0])
        if rows > cols:
            mat = [[mat[r][c] for r in range(rows)] for c in range(cols)]
            rows, cols = cols, rows
            
        valid_masks = [m for m in range(1 << rows) if not (m & (m << 1))]
        
        compat = {
            m1: [
                m2
                for m2 in valid_masks
                if not (m1 & m2) and not (m1 & (m2 << 1)) and not (m1 & (m2 >> 1))
            ]
            for m1 in valid_masks
                
        }
        
        dp = {0: 0}
        for c in range(cols):
            col_sums = {
                m: sum(mat[r][c] for r in range(rows) if (m >> r) & 1)
                
                for m in valid_masks
            }
            nxt = {m: 0 for m in valid_masks}
            for prev_m, prev_val in dp.items():
                for cur_m in compat[prev_m]:
                    val = prev_val + col_sums[cur_m]
                    if val > nxt[cur_m]:
                        nxt[cur_m] = val
                        
            dp = nxt
        return max(dp.values(), default=0)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/adjacents-are-not-allowed3528/1)