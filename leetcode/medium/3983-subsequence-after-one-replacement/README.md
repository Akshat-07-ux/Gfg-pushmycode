# Subsequence After One Replacement

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose  **at most**  one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "cat", t = "chat"

 **Output:**  true

 **Explanation:** 

- Replace s[1] from 'a' to 'h'. The resulting string is "cht".
- "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

 **Example 2:** 

 **Input:**  s = "plane", t = "apple"

 **Output:**  false

 **Explanation:** 

- The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
- Even after replacing any one character in s, it is impossible to make s a subsequence of t.

 

 **Constraints:** 

- 1 <= s.length, t.length <= 105
- s and t consist only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 285 ms (beats 45.53%)  
**Memory:** 27.5 MB (beats 48.78%)  
**Submitted:** 2026-12-11T06:12:31.807Z  

```py
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        m, n = len(s), len(t)
        if m > n:
            return False

        left = [-1] * m
        j = 0

        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            left[i] = j
            j += 1

        if left[-1] != -1:
            return True

        right = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        
        for k in range(m):
            prev_end = -1 if k == 0 else left[k - 1]
            if k > 0 and prev_end == -1:
                continue

            next_start = n if k == m - 1 else right[k + 1]
            if k < m - 1 and next_start == -1:
                continue

            if prev_end + 1 < next_start:
                return True

        return False
```

---

[View on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/)