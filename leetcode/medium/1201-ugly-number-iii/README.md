# Ugly Number III

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

An  **ugly number**  is a positive integer that is divisible by `a`, `b`, or `c`.

Given four integers `n`, `a`, `b`, and `c`, return the `nth`  **ugly number**.

 

Original
Python3
 **Example 1:** 

```
Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.

```

 **Example 2:** 

```
Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.

```

 **Example 3:** 

```
Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.

```

 

 **Constraints:** 

- 1 <= n, a, b, c <= 109
- 1 <= a  *b*  c <= 1018
- It is guaranteed that the result will be in range [1, 2 * 109].

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 40.72%)  
**Submitted:** 2026-12-01T07:24:48.519Z  

```py
import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, bc)

        def count_le(x: int) -> int:
            return (
                x // a + x //b + x // c
                - x // ab - x // bc - x // ac
                + x // abc
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return lo


        
```

---

[View on LeetCode](https://leetcode.com/problems/ugly-number-iii/)