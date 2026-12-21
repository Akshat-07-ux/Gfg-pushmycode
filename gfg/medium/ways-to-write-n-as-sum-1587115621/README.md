# Ways to Write n as Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a positive integer n, find the number of different ways in which **n** can be written as a sum of two or more positive integers. Return the answer with the modulo 109+7.

 **Examples:** 

```
Input: n = 5
Output: 6
Explanation: 1+1+1+1+1, 1+1+1+2, 1+1+3, 1+4, 2+1+2 and 2+3. So a total of 6 ways.

``` ```
Input: n = 3
Output: 2
Explanation: 1+1+1 and 1+2. So a total of 2 ways.

```

## Solution

**Language:** Python  
**Runtime:** 5.22 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T11:22:42.887Z  

```py
class Solution:

    def countWays(self, n):
        # code here
        
        mod = 10**9 + 7
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for part in range(1, n):
            for total in range(part, n + 1):
                dp[total] = (dp[total] + dp[total - part]) % mod
                
        return dp[n]
      
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/ways-to-write-n-as-sum-1587115621/1)