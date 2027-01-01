# Split into Sorted Subsequences

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an **arr** [] of integers, partition the array into the minimum number of subsequences such that every subsequence is strictly decreasing. Return the minimum number of subsequences required.

 **Examples:** 

```
Input: arr[] = [3, 5, 1, 2]
Output: 2
Explanation: We partition the array into two strictly decreasing subsequences: [3, 1] and [5, 2].

``` ```
Input: arr[] = [3, 3, 3]
Output: 3
Explanation: Since the subsequences must be strictly decreasing, no two equal elements can belong to the same subsequence. Therefore, three subsequences are required: [3], [3] and [3].

```

## Solution

**Language:** Python  
**Runtime:** 0.53 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T06:36:32.184Z  

```py
from bisect import bisect_right
class Solution:
    def minDecreasingSub(self, arr: list[int]) -> int:
        # code here
        tails = []
        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
                
            else:
                tails[idx] = x
                
        return len(tails)
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/split-into-subsequences/1)