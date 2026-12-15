from collections import deque
class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        # code here
        if x == 0:
            return 0
            
            
        n = len(adj)
        visited = [False] * n
        visited[0] = True
        q = deque([(0, 0)])
        
        while q:
            node, dist = q.popleft()
            for nxt in adj[node]:
                if nxt == x:
                    return dist + 1
                if not visited[nxt]:
                    visited[nxt] = True
                    q.append((nxt, dist + 1))
                    
        return -1
        