class Solution:
    def maxCourses(self, total: int, cost: list[int]) -> int:
        dp = [0] * (total + 1)

        for c in reversed(cost):
            refund = (c * 9) // 10
            net = c - refund
            cur = dp[:]
            for cash in range(c, total + 1):
                cand = 1 + dp[cash - net]
                if cand > cur[cash]:
                    cur[cash] = cand
            dp = cur

        return dp[total]
