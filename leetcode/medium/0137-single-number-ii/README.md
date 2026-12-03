# Q3. Single Number II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums` where every element appears  **three times**  except for one, which appears  **exactly once**.  *Find the single element and return it*.

You must implement a solution with a linear runtime complexity and use only constant extra space.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [2,2,3,2]
Output: 3

```

 **Example 2:** 

```
Input: nums = [0,1,0,1,0,1,99]
Output: 99

```

 

 **Constraints:** 

- 1 <= nums.length <= 3 * 104
- -231 <= nums[i] <= 231 - 1
- Each element in nums appears exactly three times except for one element which appears once.

## Solution

**Language:** Python  
**Runtime:** 39 ms (beats 26.75%)  
**Memory:** 21.1 MB (beats 26.42%)  
**Submitted:** 2026-12-03T07:20:41.098Z  

```py
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0

        for b in range(32):
            bit_sum = 0

            mask = 1 << b
            for num in nums:
                if num & mask:
                    bit_sum += 1
            if bit_sum % 3:
                ans |= mask
        if ans >= (1 << 31):
            ans -= 1 << 32

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/single-number-ii/)