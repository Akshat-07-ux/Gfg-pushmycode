# Probability of Knight

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an n x n chessboard and the initial position (x, y) of a Knight, find the probability that the Knight remains on the chessboard after making exactly **k** moves.

- A Knight moves in an L-shape and, from its current position, can move to any of the following 8 positions: (±2, ±1) and (±1, ±2). 
- For every move, the Knight selects one of these 8 possible moves with equal probability.
- If a move takes the Knight outside the chessboard, it is considered to have left the board and cannot return.

Return the probability as a floating-point number, rounded to at most 6 decimal places.

 **Examples:** 

```
Input: n = 8, x = 0, y = 0, k = 3
Output: 0.125000
Explanation: The probability that the Knight remains on the board after exactly 3 moves is 0.125000.
``` ```
Input: n = 4, x = 1, y = 2, k = 4
Output: 0.024414
Explanation: The probability that the Knight remains on the board after exactly 4 moves is 0.024414.
```

## Solution

**Language:** Python  
**Runtime:** 10.4 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T10:02:28.604Z  

```py
class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        # code here
        move = (
            (-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2,1),
        )
        
        dp = [[0.0] * n for _ in range(n)]
        dp[row][column] = 1.0
        
        
        for _ in range(k):
            nxt = [[0.0] * n for _ in range(n)]
            for r in range(n):
                for c in range(n):
                    p = dp[r][c]
                    if p == 0.0:
                        continue
                    step = p / 8.0
                    for dr, dc in move:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n:
                            nxt[nr][nc] += step
                            
            dp = nxt
            
        return sum(sum(r) for r in dp)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/probability-of-knight5529/1)