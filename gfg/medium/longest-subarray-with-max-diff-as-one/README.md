# Longest Subarray with Max Diff as One

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array arr[], find the maximum length of a contiguous subarray such that the difference between the maximum and minimum element is at most `1`.

 **Examples:** 

```
Input: arr[] = [8, 8, 8, 8]
Output: 4
Explanation: The longest subarray is [1, 4] where maximum = 8 and minimum = 8 and difference is 0, which is less than 1. Its length is 4. Therefore answer for this test case is 4.
``` ```
Input: arr[] = [5, 4, 5, 5, 6, 7, 8, 8, 8, 7, 6]
Output: 5
Explanation: The longest subarray is [6, 10] where maximum = 8 and minimum = 7 and difference is 1. Its length is 5. 
```

 **Constraints:** 1 ≤ n ≤ 105, n is length of the array 1 ≤ arr[i] ≤ 105

## Solution

**Language:** Python  
**Runtime:** 0.34 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T12:50:51.033Z  

```py
from collections import deque
class Solution:
    def maxLen(self, arr):
        # code here
        
        mins = deque()
        maxs = deque()
        left = 0
        ans = 0
        
        for right, val in enumerate(arr):
            while mins and arr[mins[-1]] >= val:
                mins.pop()
            mins.append(right)
            
            while maxs and arr[maxs[-1]] <= val:
                maxs.pop()
            maxs.append(right)
            
            while arr[maxs[0]] - arr[mins[0]] > 1:
                left += 1
                
                if mins[0] < left:
                    mins.popleft()
                if maxs[0] < left:
                    maxs.popleft()
                    
            ans = max(ans, right - left + 1)
            
        return ans
         
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/longest-subarray-with-max-diff-as-one/1)