# Longest Common Substring

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two strings **s1** and **s2**, find the length of the longest substring that appears in both strings.

 **Note:** The comparison is case-sensitive, meaning uppercase and lowercase characters are considered different (e.g., 'A' ≠ 'a').

 **Examples:** 

```
Input: s1 = "acbc", s2 = "abc"
Output: 2
Explanation: The longest common substring is "bc", which has a length of 2.
``` ```
Input: s1 = "YZ", s2 = "yz"
Output: 0
Explanation: Comparison is case-sensitive, so 'Y' ≠ 'y' and 'Z' ≠ 'z'. Hence, no common substring exists.

``` ```
Input: s1 = "abc", s2 = ""
Output: 0
Explanation: Since the second string is empty, no common substring exists.
```

## Solution

**Language:** Python  
**Runtime:** 6.56 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T09:51:24.592Z  

```py
class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        # code here
        n = len(s1)
        m = len(s2)
        if n == 0 or m == 0:
            return 0
            
        prev = [0] * (m + 1)
        best = 0
        
        
        for i in range(1, n + 1):
            curr = [0] * (m + 1)
            c1 = s1[i - 1]
            for j in range(1, m + 1):
                if c1 == s2[j - 1]:
                    val = prev[j - 1] + 1
                    curr[j] = val
                    if val > best:
                        best = val
            prev = curr
            
        return best
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/longest-common-substring1452/1)