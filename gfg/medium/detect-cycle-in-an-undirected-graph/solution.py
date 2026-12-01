from collections import deque


class Solution:
    def isCycle(self, adj: list) -> bool:
        n = len(adj)
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            visited[start] = True
            q = deque([(start, -1)])

            while q:
                node, parent = q.popleft()
                for nxt in adj[node]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        q.append((nxt, node))
                    elif nxt != parent:
                        return True

        return False