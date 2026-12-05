from bisect import bisect_right
class Solution:
    def minMoves(self, arr):
        # code here
        n = len(arr)
        if n <= 1:
            return 0
            
        tails = []
        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x
                
        return n - len(tails)
        