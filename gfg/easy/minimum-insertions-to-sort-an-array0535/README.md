# Minimum Moves to Sort Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array **arr[],**  that may contain duplicate elements, find the minimum number of operations required to sort the array in non-decreasing order.

In one operation, you may remove an element from its current position and insert it at any position in the array. Return the minimum number of operations required.

 **Examples:** 

```
Input: arr[] = [2, 3, 5, 1, 4, 7, 6]
Output: 3
Explanation: One possible sequence of operations is: Move 1 before 2, Move 4 before 5, Move 6 before 7. After these 3 operations, the array becomes sorted. Therefore, the minimum number of operations required is 3.
```

```
Input: arr[] = [2, 2, 1, 2]
Output: 1
Explanation: Move 1 before the first 2 to obtain [1, 2, 2, 2]. After this operation, the array becomes sorted. Therefore, the minimum number of operations required is 1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T04:33:40.944Z  

```py
from bisect import bisect_right
class Solution:
    def minMoves(self, arr):
        # code here
        n = len(arr)
        if n <= 1:
            return 0
            
        tails = []
        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x
                
        return n - len(tails)
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-insertions-to-sort-an-array0535/1)