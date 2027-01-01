class Solution:
    def maxLevel(self, h, m):
        # code here
        moves= ((-20, 5), (-5, -10), (3,2))
        memo = {}
        
        def dfs(hp, gold, last):
            key = (hp, gold, last)
            
            if key in memo:
                return memo[key]
                
                
            best = 0
            for road, (dh, dm) in enumerate(moves):
                if road == last:
                    continue
                
                nh, nm = hp + dh, gold + dm
                if nh <= 0 or nm <= 0:
                    steps = 1
                    
                else:
                    steps = 1 + dfs(nh, nm, road)
                    
                if steps > best:
                    best = steps
                    
            memo[key] = best
            return best
            
        return dfs(h, m, -1)