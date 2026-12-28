# Knight in Geekland

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

A knight is stationed at position **(x, y)** in Geekland, represented a matrix **mat[][]**, where each cell holds some points.

- At the i-th step, the knight can collect the total points from all cells reachable in exactly i knight-moves (moving the same way a knight moves on a chessboard), without revisiting any cell.
- The knight also has a magical power to pull points from the future: if he collects y points at step x, he can absorb all the points collectable at step (x + y) as well, without spending an additional step.
- If step (x + y) itself yields z points, he can further absorb step (x + y + z), and so on, while always remaining at step x and collecting the cumulative total of every step reachable this way.

Find the minimum step count that yields the maximum total points collectable this way.

 **Note:** The knight moves exactly like a knight on a chessboard. Indexing is 0-based.

 **Examples:** 

```
Input: x = 2, y = 1, mat[][] = [[7,6,8], [9,1,4], [6,2,8]]
Output: 0
Explanation:
 
At step 0, the knight is at (2,1) and has collected 2 points, the value of its own cell.
At step 1, the knight can reach cells (0,0) and (0,2) in a single knight-move, worth 7 and 8 points, totaling 15.
At step 2, cells (1,0) and (1,2) become reachable, worth 9 and 4 points, totaling 13.
Since the knight has 2 points at step 0, its magical power lets it absorb step (0+2)=2's points as well, adding 13 to its total and giving 2+13=15 points, all while still standing at step 0.
At step 1 alone, the knight already has 15 points, matching step 0's combined total.
Since both step 0 and step 1 reach the same maximum of 15 points, and the problem asks for the smallest step count that achieves the maximum, the answer is 0.

``` ```
Input: x = 0, y = 2, mat[][] = [[1,1,2,1,1], [1,3,1,3,1], [2,1,1,1,2], [1,3,1,3,1]]
Output: 0
Explanation: The step-wise points are [2, 4, 15, 6, 4] for steps 0 through 4. At step 0, the knight collects 2 points and uses his magical power to jump to step (0+2)=2, collecting 15 more points, for a total of 17 - the maximum achievable, reached at the smallest step count of 0.
```

## Solution

**Language:** Python  
**Runtime:** 1.64 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T09:22:11.277Z  

```py
from collections import deque
class Solution:

    def knightInGeekland(self, x: int, y: int, mat: list[list[int]]) -> int:
        """code here"""
        R = len(mat)
        C = len(mat[0])
        pts = []
        seen = {(x, y)}
        q = deque([(x, y)])
        
        moves = [(-2, -1), (-2, 1), (-1, -2), (-1,2), (1, -2), (1, 2),(2, -1), (2,1)]
        
        while q:
            pts.append(sum(mat[r][c] for r, c in q))
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in seen:
                        seen.add((nr, nc)); q.append((nr, nc))
                        
        for i in range(len(pts) - 1, -1, -1):
            if pts[i] and i + pts[i] < len(pts):
                pts[i] += pts[i + pts[i]]
        return max(range(len(pts)), key=lambda i: (pts[i], -i))

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/knight-in-geekland--170647/1)