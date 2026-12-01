# Lucas Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A Lucas Number is a number which is represented by the following recurrence
Ln = Ln-1 + Ln-2 for **n>1** 
L0 = 2
L1 = 1

Given a number  **n,**  find the n **th**  lucas number.

 **Note:**  Since the output may be very large calculate the answer  **modulus 10^9+7.** 

 **Examples:** 

```
Input: n = 5
Output: 11
Explanation: L3 + L4 = L5, L3 = 4 and L4 = 7
```

```
Input: n= 7
Output: 29
Explanation: L5 + L6 = L7, L5 = 11 and L6 = 18
```

 **Constraints:** 
1 <= n <= 106

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T07:37:56.922Z  

```py
class Solution:
    def lucas(self, n):
        # code here 
        mod = 10**9 + 7
        if n == 0:
            return 2 % mod
        if n == 1:
            return 1 % mod
            
        prev2, prev1 = 2, 1
        for _ in range(2, n + 1):
            curr = (prev1 + prev2) % mod
            prev2, prev1 = prev1, curr
            
        return prev1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/lucas-number4515/1)