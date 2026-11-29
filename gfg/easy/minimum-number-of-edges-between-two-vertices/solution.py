from collections import deque
class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        
        if u == v:
            return 0
            
        n = len(adj)
        visited = [False] * n
        q = deque([(u, 0)])
        visited[u] = True
        
        while q:
            curr, dist = q.popleft()
            for nxt in adj[curr]:
                if nxt == v:
                    return dist + 1
                if not visited[nxt]:
                    visited[nxt] = True
                    q.append((nxt, dist + 1))
                    
        return -1
        
        
