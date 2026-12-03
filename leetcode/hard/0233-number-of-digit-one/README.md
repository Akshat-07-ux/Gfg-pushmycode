# Q2. Number of Digit One

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an integer `n`, count  *the total number of digit* `1` *appearing in all non-negative integers less than or equal to*  `n`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 13
Output: 6

```

 **Example 2:** 

```
Input: n = 0
Output: 0

```

 

 **Constraints:** 

- 0 <= n <= 109

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 39.76%)  
**Submitted:** 2026-12-03T07:17:06.574Z  

```py
class Solution:
    def countDigitOne(self, n: int) -> int:
        total = 0
        factor = 1

        while factor <= n:
            higher = n // (factor * 10)
            curr = (n // factor) % 10
            lower = n % factor

            if curr == 0:
                total += higher * factor
            elif curr == 1:
                total += higher * factor + lower + 1
            else:
                total += (higher + 1) * factor

            factor *= 10
        return total
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-digit-one/)