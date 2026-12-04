class Solution:
    def canFillContainer(self, arr: list[int], k: int) -> bool:
        # code here
        dp = [False] * (k + 1)
        dp[0] = True
        
        for c in arr:
            if c > k:
                continue
            for total in range(c, k + 1):
                if dp[total - c]:
                    dp[total] = True
                    
            if dp[k]:
                return True
                
        return dp[k]