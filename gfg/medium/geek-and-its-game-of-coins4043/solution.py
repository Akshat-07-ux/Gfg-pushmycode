class Solution:
    def findWinner(self, n: int, x: int, y: int) -> bool:
        # code here
        
        dp = [False] * (n + 1)
        
        for i in range(1, n + 1):
            if not dp[i - 1]:
                dp[i] = True
            elif i >= x and not dp[i - x]:
                dp[i] = True
            elif i >= y and not dp[i - y]:
                dp[i] = True
                
        return dp[n]
        
