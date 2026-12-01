class Solution:
    def lucas(self, n):
        # code here 
        mod = 10**9 + 7
        if n == 0:
            return 2 % mod
        if n == 1:
            return 1 % mod
            
        prev2, prev1 = 2, 1
        for _ in range(2, n + 1):
            curr = (prev1 + prev2) % mod
            prev2, prev1 = prev1, curr
            
        return prev1