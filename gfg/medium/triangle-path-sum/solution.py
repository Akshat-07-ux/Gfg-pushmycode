class Solution:
    def minSumPath(self, triangle):
        # Code here
        dp = triangle[-1][:]
        
        for r in range(len(triangle) - 2, -1, -1):
            for c in range(len(triangle[r])):
                dp[c] = triangle[r][c] + min(dp[c], dp[c + 1])
                
        return dp[0]