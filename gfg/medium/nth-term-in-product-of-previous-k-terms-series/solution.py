MOD = 10**9 + 7
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        # code here
        k = len(arr)
        seq = [x % MOD for x in arr]
        
        if n < k:
            return seq[n]
            
        cur = 1
        for x in seq:
            cur = (cur * x) % MOD
            
        seq.append(cur)
        
        for i in range(k + 1, n + 1):
            inv = pow(seq[i - k - 1], MOD - 2, MOD)
            cur = cur * cur % MOD * inv % MOD
            seq.append(cur)
            
        return seq[n]