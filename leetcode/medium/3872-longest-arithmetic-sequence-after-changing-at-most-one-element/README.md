# Longest Arithmetic Sequence After Changing At Most One Element

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`.

A subarray is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [9,7,5,10,1]

 **Output:** 5

 **Explanation:** 

- Replace `nums[3] = 10` with 3. The array becomes `[9, 7, 5, 3, 1]`.
- Select the subarray `[ **9, 7, 5, 3, 1** ]`, which is arithmetic because consecutive elements have a common difference of -2.

 **Example 2:** 

 **Input:** nums = [1,2,6,7]

 **Output:** 3

 **Explanation:** 

- Replace `nums[0] = 1` with -2. The array becomes `[-2, 2, 6, 7]`.
- Select the subarray `[ **-2, 2, 6**, 7]`, which is arithmetic because consecutive elements have a common difference of 4.

 

 **Constraints:** 

- `4 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Solution

**Language:** Python  
**Runtime:** 1166 ms (beats 16.57%)  
**Memory:** 38.8 MB (beats 24.26%)  
**Submitted:** 2026-12-17T06:09:14.320Z  

```py
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n


        left = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)
        for i in range(n):
            if i + 1 < n:
                ans = max(ans, left[i] + 1)
            if i - 1 >= 0:
                ans = max(ans, right[i] + 1)

        for i in range(1, n - 1):
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                diff = span // 2
                l_len = left[i - 1] if (i - 1 >= 1 and nums[i - 1] - nums[i - 2] == diff) else 1
                r_len = right[i + 1] if (i + 1 < n - 1 and nums[i + 2] - nums[i + 1] == diff) else 1
                ans = max(ans, l_len + r_len + 1)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)