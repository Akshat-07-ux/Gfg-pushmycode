from collections import deque
class Solution:
    def maxLen(self, arr):
        # code here
        
        mins = deque()
        maxs = deque()
        left = 0
        ans = 0
        
        for right, val in enumerate(arr):
            while mins and arr[mins[-1]] >= val:
                mins.pop()
            mins.append(right)
            
            while maxs and arr[maxs[-1]] <= val:
                maxs.pop()
            maxs.append(right)
            
            while arr[maxs[0]] - arr[mins[0]] > 1:
                left += 1
                
                if mins[0] < left:
                    mins.popleft()
                if maxs[0] < left:
                    maxs.popleft()
                    
            ans = max(ans, right - left + 1)
            
        return ans
         