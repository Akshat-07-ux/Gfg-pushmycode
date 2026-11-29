class Solution:
    def getMinSteps(self, n):
        # code here
        
        dp = [0] * (n + 1)
        
        for i in range(2, n + 1):
            best = dp[i - 1] + 1
            if i % 2 == 0:
                best = min(best, dp[i // 2] + 1)
            if i % 3 == 0:
                best = min(best, dp[i // 3] + 1)
            dp[i] = best
            
        return dp[n]