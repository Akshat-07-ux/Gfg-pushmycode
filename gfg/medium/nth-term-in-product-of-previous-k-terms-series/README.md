# Nth Term of Product Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer **n** and an array **arr[]** of size **k,** representing the first k terms of a sequence, find the term **F(n)**. Each subsequent term is defined as the product of the previous k terms.

The sequence is defined as follows:

- F(i) = arr[i], for 0 ≤ i < k.
- F(i) = F(i - 1) × F(i - 2) ×... × F(i - k), for i ≥ k.

Here, F(i) represents the term at index i. Since the answer can be very large, return it modulo 109 + 7.

 **Note:** The sequence follows zero-based indexing.

### Examples:
```
Input: n = 5, arr[] = [1, 2]
Output: 32
Explanation: Each term is the product of the previous two terms. The sequence is [1, 2, 2, 4, 8, 32]. Therefore, F5 = 32.
``` ```
Input: n = 5, arr[] = [1, 2, 3]
Output: 648
Explanation: Each term is the product of the previous three terms. The sequence is [1, 2, 3, 6, 36, 648]. Therefore, F5 = 648.
``` ```
Input: n = 7, arr[] = [2, 3]
Output: 408146688
Explanation: The sequence is [2, 3, 6, 18, 108, 1944, 209952, 408146688]. Therefore, F7 = 408146688.
```

## Solution

**Language:** Python  
**Runtime:** 0.25 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T12:01:40.704Z  

```py
MOD = 10**9 + 7
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        # code here
        k = len(arr)
        seq = [x % MOD for x in arr]
        
        if n < k:
            return seq[n]
            
        cur = 1
        for x in seq:
            cur = (cur * x) % MOD
            
        seq.append(cur)
        
        for i in range(k + 1, n + 1):
            inv = pow(seq[i - k - 1], MOD - 2, MOD)
            cur = cur * cur % MOD * inv % MOD
            seq.append(cur)
            
        return seq[n]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-term-in-product-of-previous-k-terms-series/1)