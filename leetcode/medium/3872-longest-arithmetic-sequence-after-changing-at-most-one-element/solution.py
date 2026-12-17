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
            if i + 2 < n and nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i + 2]:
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