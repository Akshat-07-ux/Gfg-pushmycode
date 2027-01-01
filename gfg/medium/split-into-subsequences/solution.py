from bisect import bisect_right
class Solution:
    def minDecreasingSub(self, arr: list[int]) -> int:
        # code here
        tails = []
        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
                
            else:
                tails[idx] = x
                
        return len(tails)
        