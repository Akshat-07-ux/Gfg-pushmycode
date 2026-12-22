class Solution:
    
    def makeChanges(self, k, target, coins):
        # code here
        dp = {0}
        
        for _ in range(k):
            nxt = set()
            for s in dp:
                for c in coins:
                    total = s + c
                    if total <= target:
                        nxt.add(total)
                        
            if not nxt:
                return False
            dp = nxt
            
        return target in dp