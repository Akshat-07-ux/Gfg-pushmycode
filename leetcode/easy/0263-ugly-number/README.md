# Q1. Ugly Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

An  **ugly number**  is a  *positive*  integer which does not have a prime factor other than 2, 3, and 5.

Given an integer `n`, return `true`  *if*  `n`  *is an  **ugly number***.

 

Original
Python3
 **Example 1:** 

```
Input: n = 6
Output: true
Explanation: 6 = 2 × 3

```

 **Example 2:** 

```
Input: n = 1
Output: true
Explanation: 1 has no prime factors.

```

 **Example 3:** 

```
Input: n = 14
Output: false
Explanation: 14 is not ugly since it includes the prime factor 7.

```

 

 **Constraints:** 

- -231 <= n <= 231 - 1

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 19.00%)  
**Memory:** 19.2 MB (beats 41.94%)  
**Submitted:** 2026-12-03T06:29:56.247Z  

```py
class Solution:
    def isUgly(self, n: int) -> bool:

        if n <= 0:
            return False

        for p in (2, 3, 5):
            while n % p == 0:
                n //= p

        return n == 1
```

---

[View on LeetCode](https://leetcode.com/problems/ugly-number/)