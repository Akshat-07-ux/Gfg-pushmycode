# Sum of Average of all Subsets

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]** of integers, find the sum of the averages of all non-empty subsets.

 **Examples :** 

```
Input: arr[] = [1, 2, 3]
Output: 14.000000
Explanation: The non-empty subsets of the array are: {1}, {2}, {3}, {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}. Their respective averages are: 1, 2, 3, 1.5, 2, 2.5, 2. Therefore, the required sum is: 1 + 2 + 3 + 1.5 + 2 + 2.5 + 2 = 14.000000.

```

```
Input: arr[] = [2, 5]
Output: 10.500000
Explanation: The non-empty subsets of the array are: {2}, {5}, {2, 5}. Their respective averages are: 2, 5, 3.5. Therefore, the required sum is: 2 + 5 + 3.5 = 10.500000.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-11T06:15:57.230Z  

```py
import math
class Solution:
	def averageOfAllSubsets(self, arr):
		# code here
		n = len(arr)
		weight = 0.0
		
		for k in range(1, n + 1):
		    weight += math.comb(n - 1, k - 1) / k
		   
		return sum(arr) * weight
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-average-of-all-subsets3209/1)