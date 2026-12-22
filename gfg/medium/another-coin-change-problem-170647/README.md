# K Coins Change

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two integers **k** and **target**, and an array **coins[]**, determine whether it is possible to make a sum equal to target using an infinite supply of each coin such that the total number of coins used is exactly k.

 **Examples:** 

```
Input: k = 3, target = 11, coins = [1, 10, 5, 8, 6]
Output: true
Explanation: 2 coins of 5 and 1 coins of 1 can be used to make change of 11 i.e. 11 => 5+5+1.
``` ```
Input: k = 5, target = 25, coins = [7, 2, 4]
Output: true
Explanation: 3 coins 7, 2 coins of 2 can be used to make change of 25 i.e. 25 => 7+7+7+2+2.
```

 **Constraints:** 1 ≤ k, coins[i] ≤ 100 1 ≤ target ≤ 1000

## Solution

**Language:** Python  
**Runtime:** 1.29 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T08:48:38.648Z  

```py
class Solution:
    
    def makeChanges(self, k, target, coins):
        # code here
        dp = {0}
        
        for _ in range(k):
            nxt = set()
            for s in dp:
                for c in coins:
                    total = s + c
                    if total <= target:
                        nxt.add(total)
                        
            if not nxt:
                return False
            dp = nxt
            
        return target in dp
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/another-coin-change-problem--170647/1)