class Solution:
    def checkSubsequenceSum(self, arr, k):
        # code here
        mask = ( 1 << (k + 1)) - 1
        dp = 1
        for x in arr:
            if x <= k:
                dp = (dp | (dp << x)) & mask
        return bool((dp >> k) & 1)