from collections import deque
class Solution:
    def diameter(self, adj: list) -> int:
        # Code here
        n = len(adj)
        
        def bfs(start):
            dist =[-1] * n
            dist[start] = 0
            q = deque([start])
            far_node = start
            
            while q:
                curr = q.popleft()
                if dist[curr] > dist[far_node]:
                    far_node = curr
                    
                for nxt in adj[curr]:
                    if dist[nxt] == -1:
                        dist[nxt] = dist[curr] + 1
                        q.append(nxt)
                        
            return far_node, dist[far_node]
            
        u, _ = bfs(0)
        _, max_dist = bfs(u)
        return max_dist