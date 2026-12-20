# Sum of Subarray Ranges

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`. The **range** of a subarray of `nums` is the difference between the largest and smallest element in the subarray.

Return *the **sum of all** subarray ranges of* `nums` *.* 

A subarray is a contiguous **non-empty** sequence of elements within an array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.
```

 **Example 2:** 

```
Input: nums = [1,3,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.

```

 **Example 3:** 

```
Input: nums = [4,-2,-3,4,1]
Output: 59
Explanation: The sum of all subarray ranges of nums is 59.

```

 

 **Constraints:** 

- `1 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

 

 **Follow-up:** Could you find a solution with `O(n)` time complexity?

## Solution

**Language:** Python  
**Runtime:** 15 ms (beats 77.43%)  
**Memory:** 19.4 MB (beats 19.04%)  
**Submitted:** 2026-12-20T09:55:39.056Z  

```py
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0

        stack = []
        for i in range(n + 1):
            cur = nums[i] if i < n else float("inf")
            while stack and nums[stack[-1]] < cur:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        stack.clear()
        for i in range(n + 1):
            cur = nums[i] if i < n else float("-inf")
            while stack and nums[stack[-1]] > cur:
                mid = stack.pop()
                left = stack[-1] if stack else -1

                total -= nums[mid] * (mid - left) * (i - mid)

            stack.append(i)

        return total


```

---

[View on LeetCode](https://leetcode.com/problems/sum-of-subarray-ranges/)