# Q3. Closest Prime Numbers in Range

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two positive integers `left` and `right`, find the two integers `num1` and `num2` such that:

- left <= num1 < num2 <= right.
- Both num1 and num2 are prime numbers.
- num2 - num1 is the minimum amongst all other pairs satisfying the above conditions.

Return the positive integer array `ans = [num1, num2]`. If there are multiple pairs satisfying these conditions, return the one with the  **smallest**  `num1` value. If no such numbers exist, return `[-1, -1]` *.* 

 

Original
Python3
 **Example 1:** 

```
Input: left = 10, right = 19
Output: [11,13]
Explanation: The prime numbers between 10 and 19 are 11, 13, 17, and 19.
The closest gap between any pair is 2, which can be achieved by [11,13] or [17,19].
Since 11 is smaller than 17, we return the first pair.

```

 **Example 2:** 

```
Input: left = 4, right = 6
Output: [-1,-1]
Explanation: There exists only one prime number in the given range, so the conditions cannot be satisfied.

```

 

 **Constraints:** 

- 1 <= left <= right <= 106

## Solution

**Language:** Python  
**Runtime:** 1220 ms (beats 82.61%)  
**Memory:** 34 MB (beats 50.99%)  
**Submitted:** 2026-12-03T06:51:45.096Z  

```py
class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        if right < 2:
            return [-1, -1]

        is_prime = [True] * (right + 1)
        is_prime[0] = is_prime[1] = False

        p = 2
        while p * p <= right:
            if is_prime[p]:
                for mult in range(p * p, right + 1, p):
                    is_prime[mult] = False
            p += 1

        prev = -1
        best = [-1, -1]
        min_gap = float("inf")

        for x in range(max(2, left), right + 1):
            if is_prime[x]:
                if prev != -1:
                    gap = x - prev
                    if gap < min_gap:
                        min_gap = gap
                        best = [prev, x]
                        if gap <= 2:
                            return best
                prev = x

        return best
```

---

[View on LeetCode](https://leetcode.com/problems/closest-prime-numbers-in-range/)