from functools import cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)

        def token_lengths(s: str, start: int):
            val = 0
            for end in range(start, min(start + 3, len(s))):
                if not s[end].isdigit():
                    break
                val = val * 10 + int(s[end])
                yield val, end + 1

        @cache
        def dfs(i: int, j: int, balance: int) -> bool:
            if i == n1 and j == n2:
                return balance == 0

            if i < n1 and s1[i].isdigit():
                return any(
                    dfs(nxt, j, balance + length)
                    for length, nxt in token_lengths(s1, i)
                )

            if j < n2 and s2[j].isdigit():
                return any(
                    dfs(i, nxt, balance - length)
                    for length, nxt in token_lengths(s2, j)
                )

            if balance > 0:
                return j < n2 and s2[j].islower() and dfs(i, j + 1, balance -1 )
            
            if balance < 0:
                return i < n1 and s1[i].islower() and dfs(i + 1, j, balance +1)

            return (
                i < n1
                and j < n2
                and s1[i] == s2[j]
                and dfs(i + 1, j + 1, 0)
            )

        return dfs(0, 0, 0)