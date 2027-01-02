class Solution:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        # code here
        def countofmax(bound: int) -> int:
            total = 0
            streak = 0
            for x in arr:
                if x <= bound:
                    streak += 1
                    total += streak
                    
                else:
                    streak = 0
                    
            return total
            
        return countofmax(r) - countofmax(l - 1)