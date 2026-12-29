from collections import Counter
class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        
        freq = Counter(arr)
        return max(freq.values())