class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        lim = 10**5

        cands = [
            nums[-1] * nums[-2] * nums[-3],
            nums[0] * nums[1] * nums[-1],
            nums[-1] * nums[-2] * lim,
            nums[0] * nums[1] * lim,
            nums[0] * nums[-1] * (-lim),
        ]
        return max(cands)