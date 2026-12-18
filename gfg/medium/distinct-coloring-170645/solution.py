class Solution:
    def distinctColoring(self, r: list[int], g: list[int], b: list[int]) -> int:
        # code here
        prev_r, prev_g, prev_b = r[0], g[0], b[0]
        
        for i in range(1, len(r)):
            cur_r = r[i] + min(prev_g, prev_b)
            cur_g = g[i] + min(prev_r, prev_b)
            cur_b = b[i] + min(prev_r, prev_g)
            prev_r, prev_g, prev_b = cur_r, cur_g, cur_b
            
        return min(prev_r, prev_g, prev_b)