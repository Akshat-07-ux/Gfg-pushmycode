class Solution:
    def distinctSum(self, nums):
        # code here
        dp = {0}
        for x in nums:
            dp |= {s + x for s in dp}
            
        return sorted(dp)