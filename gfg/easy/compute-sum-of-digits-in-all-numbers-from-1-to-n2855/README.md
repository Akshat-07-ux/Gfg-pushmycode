# Sum of Digits from 1 to n

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer  **n**, find the total  **sum**  of  **digits**  of all numbers from 1 to n.

 **Examples:** 

```
Input: n = 5
Output: 15
Explanation: 1 + 2 + 3 + 4 + 5 = 15
```

```
Input: n = 12
Output: 51
Explanation: 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + (1 + 0) + (1 + 1) + (1 + 2) = 51
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T06:06:51.450Z  

```py
class Solution:
    def sumOfDigits(self, n):
        # code here
        res = 0
        p = 1
        
        while p <= n:
            hi = n // (p * 10)
            d = (n // p) % 10
            lo = n % p
            
            res += hi * 45 * p
            res += (d * (d - 1) * p) // 2
            res += d * (lo + 1)
            
            p *= 10
        
        return res
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/compute-sum-of-digits-in-all-numbers-from-1-to-n2855/1)