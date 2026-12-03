# Q1. Permutation Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

The set `[1, 2, 3,..., n]` contains a total of `n!` unique permutations.

By listing and labeling all of the permutations in order, we get the following sequence for `n = 3`:

- "123"
- "132"
- "213"
- "231"
- "312"
- "321"

Given `n` and `k`, return the `kth` permutation sequence.

 

Original
Python3
 **Example 1:** 

```
Input: n = 3, k = 3
Output: "213"

```

 **Example 2:** 

```
Input: n = 4, k = 9
Output: "2314"

```

 **Example 3:** 

```
Input: n = 3, k = 1
Output: "123"

```

 

 **Constraints:** 

- 1 <= n <= 9
- 1 <= k <= n!

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.5 MB (beats 20.98%)  
**Submitted:** 2026-12-03T06:36:55.350Z  

```py
from math import factorial
class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        
        digits = [str(i) for i in range(1, n + 1)]
        k -= 1
        ans = []

        for rem in range(n, 0, -1):
            block = factorial(rem - 1)
            idx = k // block
            ans.append(digits.pop(idx))
            k %= block

        return "".join(ans)
```

---

[View on LeetCode](https://leetcode.com/problems/permutation-sequence/)