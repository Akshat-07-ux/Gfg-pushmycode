# Maximum of arr[j] – arr[i] + arr[l] – arr[k]

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]**  of integres. Find the maximum value of arr[j] – arr[i] + arr[l] – arr[k], such that  **i**  <  **j**  <  **k**  <  **l**.

 **Examples:** 

```
Input: arr[] = [1, 2, 3]
Output: -1
Explanation: arr.size() < 4 so no such i, j, k, l is possible.

```

```
Input: arr[] = [4, 8, 9, 2, 20]
Output: 23
Explanation: Here i = 0, j = 2, k = 3, l = 4 so arr[j] – arr[i] + arr[l] – arr[k] = 9 – 4 + 20 – 2 = 23

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T06:17:56.848Z  

```py
import math
class Solution:
    def maxValue(self, arr):
        # code here.
        n = len(arr)
        if n < 4:
            return -1
            
        best_1 = -math.inf
        best_2 = -math.inf
        best_3 = -math.inf
        best_4 = -math.inf
        
        
        for idx, val in enumerate(arr):
            if idx >= 3:
                best_4 = max(best_4, best_3 + val)
            if idx >= 2:
                best_3 = max(best_3, best_2 - val)
            if idx >= 1:
                best_2 = max(best_2, best_1 + val)
            best_1 = max(best_1, -val)
            
        return best_4

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-value5946/1)