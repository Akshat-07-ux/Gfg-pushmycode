# Minimum Steps to Make 1

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n**, count minimum steps to minimize it to 1 using the following operations :

- If n is divisible by 2 then you may reduce n to n/2.
- If n is divisible by 3 then you may reduce n to n/3.
- Decrement n by 1 (No condition for this)

 **Examples:** 

```
Input: n = 10
Output: 3
Explanation: 10 - 1 = 9 / 3 = 3 / 3 = 1

```

```
Input: n = 1
Output: 0
Explanation: n is 1
```

 **Constraints:** 
1 ≤ n ≤ 104

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T06:17:33.352Z  

```py
class Solution:
    def getMinSteps(self, n):
        # code here
        
        dp = [0] * (n + 1)
        
        for i in range(2, n + 1):
            best = dp[i - 1] + 1
            if i % 2 == 0:
                best = min(best, dp[i // 2] + 1)
            if i % 3 == 0:
                best = min(best, dp[i // 3] + 1)
            dp[i] = best
            
        return dp[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-steps-to-minimize-n-as-per-given-condition0618/1)