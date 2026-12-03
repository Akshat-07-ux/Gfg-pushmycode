# Q2. Single Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a  **non-empty**  array of integers `nums`, every element appears  *twice*  except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

 

Original
Python3
 **Example 1:** 

 **Input:**  nums = [2,2,1]

 **Output:**  1

 **Example 2:** 

 **Input:**  nums = [4,1,2,1,2]

 **Output:**  4

 **Example 3:** 

 **Input:**  nums = [1]

 **Output:**  1

 

 **Constraints:** 

- 1 <= nums.length <= 3 * 104
- -3  *104 <= nums[i] <= 3*  104
- Each element in the array appears twice except for one element which appears only once.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 83.89%)  
**Memory:** 21.2 MB (beats 68.38%)  
**Submitted:** 2026-12-03T07:08:41.521Z  

```py
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        acc = 0
        for num in nums:
            acc ^= num
        return acc
```

---

[View on LeetCode](https://leetcode.com/problems/single-number/)