class Solution:
    def subsetXOR(self, arr, k):
        # code here
        dp = {0: 1}
        for x in arr:
            nxt = dp.copy()
            for val, cnt in dp.items():
                s = val ^ x
                nxt[s] = nxt.get(s, 0) + cnt
                
            dp = nxt
        return dp.get(k, 0)