class Solution:
    def countWays(self, n):
        # code here
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            dp[i] = dp[i - 1]
            if i >= 3:
                dp[i] += dp[i - 3]
                
            if i >= 4:
                dp[i] += dp[i - 4]
                
        return dp[n]