class Solution:
    def waterOverflow(self, k: int, r: int, c: int) -> float:
        # code here
        row = [float(k)]
        
        for i in range(1, r):
            nxt = [0.0] * (i + 1)
            for j, amt in enumerate(row):
                if amt > 1.0:
                    half = (amt - 1.0) / 2.0
                    nxt[j] += half
                    nxt[j + 1] += half
                    
            row = nxt
            
        return min(1.0, row[c - 1])