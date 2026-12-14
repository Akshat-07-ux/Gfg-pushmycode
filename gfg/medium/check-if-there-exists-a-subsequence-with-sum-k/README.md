# Subsequence with Sum K

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array  **arr[]**  and target sum **k**, check if there exists a subsequence such that the sum of all elements in the subsequence equals to k.

 **Examples:** 

```
Input: arr = [10, 1, 2, 7, 6, 1, 5], k = 8.
Output: true
Explanation: Subsequences like [2, 6], [1, 7] sum upto 8

```

```
Input: arr = [2, 3, 5, 7, 9], k = 100. 
Output: false
Explanation: No subsequence can sum upto 100
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T06:43:39.832Z  

```py
class Solution:
    def checkSubsequenceSum(self, arr, k):
        # code here
        mask = ( 1 << (k + 1)) - 1
        dp = 1
        for x in arr:
            if x <= k:
                dp = (dp | (dp << x)) & mask
        return bool((dp >> k) & 1)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-if-there-exists-a-subsequence-with-sum-k/1)