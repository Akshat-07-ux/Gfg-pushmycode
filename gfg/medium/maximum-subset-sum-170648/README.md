# Max Sum with At Least 1 of Every Adjacent

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array **arr[].** Find the maximum subset-sum of elements that you can make from the given array such that for every two consecutive elements in the array, at least one of the elements is present in our subset. 

 **Examples:** 

```
Input: arr[] = [1, -1, 3, 4]
Output: 8
Explanation: 
We can choose 0th,2nd & 3rd index(0 based Index),so that it can satisfy the condition & can make maximum sum 8.

``` ```
Input: arr[] = [0, 2, 0]
Output: 2
Explanation: We can choose 1st index. Here the maximum possible sum is 2.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T09:48:33.730Z  

```py
class Solution:
    def maxSum(self, arr):
        # code here
        n = len(arr)
        take = arr[0]
        skip = 0
        
        for i in range(1, n):
            nxt_take = arr[i] + (take if take > skip else skip)
            
            skip = take
            take = nxt_take
            
        return take if take > skip else skip
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-subset-sum--170648/1)