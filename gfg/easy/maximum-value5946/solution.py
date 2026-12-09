import math
class Solution:
    def maxValue(self, arr):
        # code here.
        n = len(arr)
        if n < 4:
            return -1
            
        best_1 = -math.inf
        best_2 = -math.inf
        best_3 = -math.inf
        best_4 = -math.inf
        
        
        for idx, val in enumerate(arr):
            if idx >= 3:
                best_4 = max(best_4, best_3 + val)
            if idx >= 2:
                best_3 = max(best_3, best_2 - val)
            if idx >= 1:
                best_2 = max(best_2, best_1 + val)
            best_1 = max(best_1, -val)
            
        return best_4
