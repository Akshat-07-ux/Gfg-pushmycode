class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # code here
        diff = [0] * (n + 1)
        
        for l, r, count in intervals:
            diff[l] += count
            diff[r + 1] -= count
            
        ans = [0] * n
        cur = 0
        
        for i in range(n):
            cur += diff[i]
            ans[i] = cur
            
        return ans