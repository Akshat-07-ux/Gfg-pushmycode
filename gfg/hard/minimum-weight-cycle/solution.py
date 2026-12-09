import heapq
import math
class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        # code here
        n = len(adj)
        ans = math.inf
        
        def shortest_path(src: int, dst: int, skip_u: int, skip_v: int) -> int:
            dist = [math.inf] * n
            dist[src] = 0
            pq = [(0, src)]
            
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == dst:
                    return d
                    
                for v, w in adj[u]:
                    if (u == skip_u and v == skip_v) or (u == skip_v and v == skip_u):
                        continue
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
                        
            return math.inf
            
        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    path_cost = shortest_path(u, v, u, v)
                    if path_cost != math.inf:
                        ans = min(ans, path_cost + w)
        return 0 if ans == math.inf else int(ans)
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    