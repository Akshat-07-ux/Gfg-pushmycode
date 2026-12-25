class Solution:
    def countPaths (self, N):
        # code here 
        mod = 10**9 + 7
        ato = 1
        atot = 0
        
        for _ in range(N):
            nxto = (3 * atot) % mod
            nxtot = (ato + 2 * atot) % mod
            ato, atot = nxto, nxtot
            
        return ato