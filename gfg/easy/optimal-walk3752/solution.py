class Solution:
    def optimalWalk(self, n, a, b):
        # code here
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i - 1] + a
            if i % 2 == 0:
                dp[i] = min(dp[i], dp[i // 2] + b)
            else:
                dp[i] = min(dp[i], dp[(i + 1) // 2] + b + a)
        return dp[n]