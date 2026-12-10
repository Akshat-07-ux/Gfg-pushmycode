class Solution:
    def collatzLength(self, n: int) -> int:
        # code here
        memo = {1: 1}
        
        def get_l(x: int) -> int:
            if x in memo:
                return memo[x]
            if x % 2 == 0:
                length = 1 + get_l(x // 2)
                
            else:
                length = 1 + get_l(3 * x + 1)
            memo[x] = length
            return length
            
        best = 0
        
        for start in range(1, n + 1):
            cur = get_l(start)
            if cur > best:
                best = cur
        return best