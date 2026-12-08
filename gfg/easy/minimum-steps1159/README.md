# Minimum Steps with p or q Moves

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are standing at the bottom of a staircase with  **exactly n**  stairs. You can take steps of size  **p**  or  **q** at a time, calculate the  **minimum**  number of steps required to reach exactly the n-th stair using only these step sizes.

You can take any combination of steps of size p and q to achieve this.

If it is not possible to reach exactly n stairs using any combination of steps of size p and q, return  **-1**.

 **Examples:** 

```
Input: n = 15, p = 2, q = 3
Output: 5
Explanation: The 15th stair can be reached using five moves of size 3: 3 + 3 + 3 + 3 + 3 = 15.
Hence, the minimum number of moves required is 5.
```

```
Input: n = 19, p = 4, q = 3
Output: 5
Explanation: One optimal sequence of moves is: 4 + 4 + 4 + 4 + 3 = 19
Thus, the 19th stair can be reached in 5 moves.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T06:03:31.176Z  

```py
class Solution:
    def moves(self, n, p, q):
        # code here
        dp = [-1] * (n + 1)
        dp[0] = 0
        
        for step in (p, q):
            if step <= n:
                for i in range(step, n + 1):
                    if dp[i - step] != -1:
                        cand = dp[i - step] + 1
                        if dp[i] == -1 or cand < dp[i]:
                            dp[i] = cand
        return dp[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-steps1159/1)