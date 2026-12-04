# K Liters using Given Vessels

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]**  containing the capacities of available vessels and an integer  **k**, find if it is possible to obtain exactly k liters of water using the vessels. Each vessel can be used any number of times, but whenever a vessel is used, its entire capacity must be added. Return true if exactly k liters can be obtained; otherwise, return false.

 **Examples:** 

```
Input: arr[] = [6, 3, 4, 2, 1], k = 20
Output: true
Explanation: Use the 6-liter vessel 3 times and the 2-liter vessel once: 6 + 6 + 6 + 2 = 20.
```

```
Input: arr[] = [2, 4, 3], k = 15
Output: true
Explanation: Use the 3-liter vessel 5 times: 3 + 3 + 3 + 3 + 3 = 15.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-04T06:51:35.452Z  

```py
class Solution:
    def canFillContainer(self, arr: list[int], k: int) -> bool:
        # code here
        dp = [False] * (k + 1)
        dp[0] = True
        
        for c in arr:
            if c > k:
                continue
            for total in range(c, k + 1):
                if dp[total - c]:
                    dp[total] = True
                    
            if dp[k]:
                return True
                
        return dp[k]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/charul-and-vessels0209/1)