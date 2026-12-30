class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        seen = 0
        for s in arr:
            if freq[s] == 1:
                seen += 1
                if seen == k:
                    return s

        return ""