# All Distinct Subset Sums

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **arr[]** of integers, generate all possible distinct subset (or subsequence) sums and return in sorted order.

A subset may contain any number of elements, including the empty subset.

 **Examples :** 

```
Input: arr[] = [1, 2]
Output: [0, 1, 2, 3]
Explanation: Four distinct sums can be calculated which are 0, 1, 2 and 3. 
0 if we do not choose any number.
1 if we choose only 1.
2 if we choose only 2.
3 if we choose 1 and 2.

``` ```
Input: arr[] = [1,2,3]
Output: [0, 1, 2, 3, 4, 5, 6]
Explanation: Seven distinct sum can be calculated which are 0, 1, 2, 3, 4, 5 and 6.
0 if we do not choose any number.
1 if we choose only 1.
2 if we choose only 2.
3 if we choose only 3.
4 if we choose 1 and 3.
5 if we choose 2 and 3.
6 if we choose 1, 2 and 3.  
```

 **Constraints:** 1 ≤ n, arr[i]≤ 500 1 ≤ arr[i]≤ 103  total sum of elements of arr[] is ≤ 2.5 x 104

## Solution

**Language:** Python  
**Runtime:** 4.29 s  
**Memory:** N/A  
**Submitted:** 2026-12-24T06:11:38.265Z  

```py
class Solution:
    def distinctSum(self, nums):
        # code here
        dp = {0}
        for x in nums:
            dp |= {s + x for s in dp}
            
        return sorted(dp)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/find-all-distinct-subset-or-subsequence-sums4424/1)