# Filling Bucket Using 1 and 2

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a Bucket having a capacity of  **n** litres, find and return the number of ways to fill it using two bottles of capacity of 1 Litre and 2 Litre only.

 **Note:** The order in which the bottles are used matters. For example, 1 + 2 and 2 + 1 are considered different ways.

 **Examples:** 

```
Input: n = 3
Output: 3 
Explanation: There are three ways 1 + 1 + 1, 2 + 1 and 1 + 2.
``` ```
Input: n = 4
Output: 5 
Explanation: There are 5 ways 2 + 2, 1 + 1 + 1 + 1, 2 + 1 + 1, 1 + 2 + 1 and 1 + 1 + 2.

```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T05:45:45.739Z  

```py
class Solution:
    def fillingBucket(self, n: int) -> int:
        # code here
        if n <= 2:
            return n
        
        prev2, prev1 = 1, 2
        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
            
        return prev1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/filling-bucket0529/1)