from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        max_dq = deque()
        left = 0
        total = 0
        best = 0
        
        for right, val in enumerate(arr):
            total += val
            
            while max_dq and arr[max_dq[-1]] <= val:
                max_dq.pop()
            max_dq.append(right)
            
            
            while left <= right:
                while max_dq and max_dq[0] < left:
                    max_dq.popleft()
                peak = arr[max_dq[0]]
                
                cost = peak * (right - left + 1) - total
                if cost <= k:
                    break
                
                total -= arr[left]
                left += 1
                
            best = max(best, right - left + 1)
        
        return best