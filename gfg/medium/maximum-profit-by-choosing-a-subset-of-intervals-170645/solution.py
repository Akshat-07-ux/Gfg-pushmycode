from bisect import bisect_right
class Solution:
    def maxProfit(self, intervals):
        # code here
        intervals.sort(key=lambda x: x[1])
        
        ends = [x[1] for x in intervals]
        
        n = len(intervals)
        dp = [0] * (n + 1)
        
        for i in range(n):
            s, e, p = intervals[i]
            prev = bisect_right(ends, s)
            dp[i + 1] = max(dp[i], dp[prev] + p)
            
        return dp[n]