class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]
        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * (n + 1)
        order = []

        for start in range(1, n + 1):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, 0)]
            while stack:
                node, idx = stack[-1]
                if idx < len(adj[node]):
                    stack[-1] = (node, idx + 1)
                    nxt = adj[node][idx]
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, 0))
                else:
                    order.append(node)
                    stack.pop()

        comp = [-1] * (n + 1)
        comp_sizes = []

        for start in reversed(order):
            if comp[start] != -1:
                continue
            cid = len(comp_sizes)
            comp[start] = cid
            size = 0
            stack = [start]
            while stack:
                node = stack.pop()
                size += 1
                for prev in rev[node]:
                    if comp[prev] == -1:
                        comp[prev] = cid
                        stack.append(prev)
            comp_sizes.append(size)

        has_outgoing = [False] * len(comp_sizes)
        for u in range(1, n + 1):
            cu = comp[u]
            if has_outgoing[cu]:
                continue
            for v in adj[u]:
                if comp[v] != cu:
                    has_outgoing[cu] = True
                    break

        sinks = [i for i, out in enumerate(has_outgoing) if not out]
        if len(sinks) != 1:
            return 0
        return comp_sizes[sinks[0]]