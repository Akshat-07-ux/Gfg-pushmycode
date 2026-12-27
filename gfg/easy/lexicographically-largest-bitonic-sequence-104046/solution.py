class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        # code here
        span = r - l
        if n > 2 * span + 1:
            return [-1]
            
            
        peak_idx = max(1, n - 1 - span)
        
        res = [0] * n
        res[peak_idx] = r
        
        for i in range(peak_idx - 1, -1, -1):
            res[i] = res[i + 1] - 1
            
        for i in range(peak_idx + 1, n):
            res[i] = res[i - 1] - 1
            
        return res