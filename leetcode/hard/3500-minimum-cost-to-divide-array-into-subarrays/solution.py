from itertools import accumulate
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = list(accumulate(nums))
        pc = list(accumulate(cost))
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            prev = pc[i - 1] if i else 0
            rem = pc[-1] - prev
            dp[i] = min(
                pn[j] * (pc[j] - prev) + k * rem + dp[j + 1]
                for j in range(i, n)
            )
        return dp[0]