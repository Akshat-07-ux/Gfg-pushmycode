from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            g[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = next((k for k, d in deg.items() if d == 1), pairs[0][0])

        route, st = [], [start]
        while st:
            while g[st[-1]]:
                st.append(g[st[-1]].pop())
            route.append(st.pop())

        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]
        