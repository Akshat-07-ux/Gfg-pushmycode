from collections import deque
class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        # code here
        n = len(adj)
        ans = float("inf")
        
        for start in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[start] = 0
            q = deque([start])
            
            while q:
                u = q.popleft()
                if 2 * dist[u] >= ans:
                    continue
                
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)
                        
                    elif v != parent[u]:
                        ans = min(ans, dist[u] + dist[v] + 1)
                        if ans == 3:
                            return 3
        return -1 if ans == float("inf") else int(ans)
        