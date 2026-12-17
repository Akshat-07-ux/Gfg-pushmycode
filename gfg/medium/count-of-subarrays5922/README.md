# Count of Subarrays

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **arr[]** of positive integers and an integer **k**. The special value of each contiguous subarray of given array is the maximum element present in that subarray.

Return the number of subarrays having special value strictly greater than k.

 **Note :**  Since the answer can be very large, return it modulo 109+7.

 **Examples:** 

```
Input: k = 2, arr[] = [3, 2, 1]
Output: 3
Explanation: The subarrays having value strictly greater than K are: [3], [3, 2] and [3, 2, 1]. Thus there are 3 such subarrays.

``` ```
Input: k = 1, arr[] = [1, 2, 3, 4]
Output: 9
Explanation: There are 9 subarrays having value strictly greater than K.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-17T06:27:04.573Z  

```py
class Solution:
    def countSubarray(self, arr, k):
        # code here
        mod = 10**9 + 7
        n = len(arr)
        
        total = n * (n + 1) // 2
        
        invalid = 0
        run = 0
        for x in arr:
            if x <= k:
                run += 1
                
            else:
                invalid += run * (run + 1) // 2
                run = 0
        invalid += run * (run + 1) // 2
        
        return (total - invalid) % mod
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-of-subarrays5922/1)