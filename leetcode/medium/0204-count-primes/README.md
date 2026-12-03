# Q1. Count Primes

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer `n`, return  *the number of prime numbers that are strictly less than*  `n`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 10
Output: 4
Explanation: There are 4 prime numbers less than 10, they are 2, 3, 5, 7.

```

 **Example 2:** 

```
Input: n = 0
Output: 0

```

 **Example 3:** 

```
Input: n = 1
Output: 0

```

 

 **Constraints:** 

- 0 <= n <= 5 * 106

## Solution

**Language:** Python  
**Runtime:** 1572 ms (beats 57.81%)  
**Memory:** 65.5 MB (beats 88.65%)  
**Submitted:** 2026-12-03T06:49:14.649Z  

```py
class Solution:
    def countPrimes(self, n: int) -> int:

        if n <= 2:
            return 0

        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        p = 2
        while p * p < n:
            if is_prime[p]:
                for mult in range(p * p, n, p):
                    is_prime[mult] = False
            p += 1
        return sum(is_prime)


        
```

---

[View on LeetCode](https://leetcode.com/problems/count-primes/)