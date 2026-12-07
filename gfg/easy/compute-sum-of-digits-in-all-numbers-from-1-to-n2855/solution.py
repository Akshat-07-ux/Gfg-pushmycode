class Solution:
    def sumOfDigits(self, n):
        # code here
        res = 0
        p = 1
        
        while p <= n:
            hi = n // (p * 10)
            d = (n // p) % 10
            lo = n % p
            
            res += hi * 45 * p
            res += (d * (d - 1) * p) // 2
            res += d * (lo + 1)
            
            p *= 10
        
        return res