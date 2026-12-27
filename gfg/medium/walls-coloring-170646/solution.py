class Solution:

    def minCost(self, colors: list[list[int]]) -> int:
        # code here
        p, b, y = colors[0]
        
        for np, nb, ny in colors[1:]:
            p, b, y = (
                np + min(b, y),
                nb + min(p, y),
                ny + min(p, b),
            )
            
        return min(p, b, y)