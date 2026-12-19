class Solution:
    def maxSum(self, arr):
        # code here
        n = len(arr)
        take = arr[0]
        skip = 0
        
        for i in range(1, n):
            nxt_take = arr[i] + (take if take > skip else skip)
            
            skip = take
            take = nxt_take
            
        return take if take > skip else skip