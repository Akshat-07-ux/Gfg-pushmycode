class Solution:
    def countSubarray(self, arr, k):
        # code here
        mod = 10**9 + 7
        n = len(arr)
        
        total = n * (n + 1) // 2
        
        invalid = 0
        run = 0
        for x in arr:
            if x <= k:
                run += 1
                
            else:
                invalid += run * (run + 1) // 2
                run = 0
        invalid += run * (run + 1) // 2
        
        return (total - invalid) % mod