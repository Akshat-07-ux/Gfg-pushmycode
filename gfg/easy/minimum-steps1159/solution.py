class Solution:
    def moves(self, n, p, q):
        # code here
        dp = [-1] * (n + 1)
        dp[0] = 0
        
        for step in (p, q):
            if step <= n:
                for i in range(step, n + 1):
                    if dp[i - step] != -1:
                        cand = dp[i - step] + 1
                        if dp[i] == -1 or cand < dp[i]:
                            dp[i] = cand
        return dp[n]