class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        # code here
        n = len(arr)
        if n <= 1:
            return 0
            
        arr.sort()
        ans = arr[-1] - arr[0]
        
        base_min = arr[0] + k
        base_max = arr[-1] - k
        
        for i in range(1, n):
            if arr[i] < k:
                continue
            
            low = arr[i] - k if arr[i] - k < base_min else base_min
            high = arr[i - 1] + k if arr[i - 1] + k > base_max else base_max
            
            diff = high - low
            if diff < ans:
                ans = diff
                
        return ans