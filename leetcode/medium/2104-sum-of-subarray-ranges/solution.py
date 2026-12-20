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

