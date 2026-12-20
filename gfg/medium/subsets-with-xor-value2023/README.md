# Count Subsets with Given XOR

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers **arr[]** and an integer **k**, find the total number of subsets of arr whose XOR value is equal to k.

 **Examples:** 

```
Input: arr = [6, 9, 4, 2], k = 6
Output: 2
Explanation: The subsets having XOR equal to 6 are {6} and {4, 2}.
``` ```
Input: arr = [1, 2, 3, 4, 5], k = 4
Output: 4
Explanation: The subsets having XOR equal to 4 are {4}, {1, 5}, {1, 2, 3, 4}, and {2, 3, 5}.
```

## Solution

**Language:** Python  
**Runtime:** 0.1 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T09:58:45.288Z  

```py
class Solution:
    def subsetXOR(self, arr, k):
        # code here
        dp = {0: 1}
        for x in arr:
            nxt = dp.copy()
            for val, cnt in dp.items():
                s = val ^ x
                nxt[s] = nxt.get(s, 0) + cnt
                
            dp = nxt
        return dp.get(k, 0)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/subsets-with-xor-value2023/1)