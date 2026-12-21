class Solution:

    def countWays(self, n):
        # code here
        
        mod = 10**9 + 7
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for part in range(1, n):
            for total in range(part, n + 1):
                dp[total] = (dp[total] + dp[total - part]) % mod
                
        return dp[n]
      