class Solution:
    def minTime(self, times: list[int]) -> int:
        # code here
        n = len(times)
        if n == 1:
            return times[0]
            
        times.sort()
        total = 0
        
        while n > 3:
            opt = times[n - 1] + times[n - 2] + 2 * times[0]
            
            optb = times[n - 1] + times[0] + 2 * times[1]
            
            total += min(opt, optb)
            n -= 2
            
        if n == 3:
            total += times[0] + times[1] + times[2]
            
        else:
            total += times[1]
            
        return total