from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        can_map = defaultdict(set)
        for old, new in mappings:
            can_map[old].add(new)

        n, m = len(s), len(sub)

        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                target = s[start + offset]
                curr = sub[offset]
                if curr != target and target not in can_map[curr]:
                    matched = False
                    break
            if matched:
                return True
        return False