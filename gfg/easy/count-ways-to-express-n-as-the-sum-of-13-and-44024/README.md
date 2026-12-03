# Ways to Express as Sum of 1, 3 and 4

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer  **n**, count the number of ways to express  **n** as a sum of 1, 3 and 4.

Note: The answer will always fit into a 32-bit integer.

 **Examples:** 

```
Input: n = 4
Output: 4
Explanation: There is 4 ways to represent 4 as sum of 1, 3 and 4: (1+1+1+1), (1+3), (3+1) and (4).

```

```
Input: n = 3
Output: 2
Explanation: There is 2 ways to represent 3 as sum of 1, 3 and 4: (1+1+1) and (3).
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T06:25:03.704Z  

```py
class Solution:
    def countWays(self, n):
        # code here
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            dp[i] = dp[i - 1]
            if i >= 3:
                dp[i] += dp[i - 3]
                
            if i >= 4:
                dp[i] += dp[i - 4]
                
        return dp[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-ways-to-express-n-as-the-sum-of-13-and-44024/1)