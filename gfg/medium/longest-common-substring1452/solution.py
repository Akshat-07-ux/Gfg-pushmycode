class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        # code here
        n = len(s1)
        m = len(s2)
        if n == 0 or m == 0:
            return 0
            
        prev = [0] * (m + 1)
        best = 0
        
        
        for i in range(1, n + 1):
            curr = [0] * (m + 1)
            c1 = s1[i - 1]
            for j in range(1, m + 1):
                if c1 == s2[j - 1]:
                    val = prev[j - 1] + 1
                    curr[j] = val
                    if val > best:
                        best = val
            prev = curr
            
        return best