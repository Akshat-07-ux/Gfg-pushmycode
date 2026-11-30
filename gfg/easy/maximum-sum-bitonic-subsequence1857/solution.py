class Solution:
    def maxSumBS(self, arr):
        # code here
        rank = {v: i + 1 for i, v in enumerate(sorted(set(arr)))}
        def run(seq):
            bit, out = [0] * (len(rank) + 1), []
            
            for x in seq:
                r, best, cur = rank[x] - 1, 0, x
                while r > 0:
                    best, r = max(best, bit[r]), r & (r - 1)
                    
                cur += best
                r = rank[x]
                while r < len(bit):
                    bit[r], r = max(bit[r], cur), r + (r & -r)
                out.append(cur)
                
            return out
        return max(a + b - x for a, b, x in zip(run(arr), run(arr[::-1])[::-1], arr))
            