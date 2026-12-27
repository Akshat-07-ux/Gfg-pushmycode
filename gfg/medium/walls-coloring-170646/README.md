# Walls Coloring

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

There are **n** walls in Geeksland. Each wall can be painted with one of three colors: pink **,** black, or yellow. The cost of painting the **ith** wall with each color is given by colors[i][0], colors[i][1], and colors[i][2], respectively. Find the minimum total cost to paint all the walls such that no two adjacent walls have the same color.

 **Examples:** 

```
Input: colors[][] = [[14, 2, 11], [11, 14, 5], [14, 3, 10]]
Output: 10
Explanation: Color wall 0 with black. Cost = 2. Color wall 1 with yellow. Cost = 5. Color wall 2 with black. Cost = 3. Total Cost = 2 + 5 + 3 = 10
``` ```
Input: colors[][] = [[1, 2, 3], [1, 4, 6]]
Output: 3
Explanation: Color wall 0 with black. Cost = 2 Color wall 1 with pink. Cost = 1 Total Cost = 1 + 2 = 3
```

## Solution

**Language:** Python  
**Runtime:** 0.54 s  
**Memory:** N/A  
**Submitted:** 2026-12-27T07:34:23.614Z  

```py
class Solution:

    def minCost(self, colors: list[list[int]]) -> int:
        # code here
        p, b, y = colors[0]
        
        for np, nb, ny in colors[1:]:
            p, b, y = (
                np + min(b, y),
                nb + min(p, y),
                ny + min(p, b),
            )
            
        return min(p, b, y)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/walls-coloring--170646/1)