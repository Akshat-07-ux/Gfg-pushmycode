class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # code here
        if src == dst:
            return 0
            
        INF = float('inf')
        dist = [INF] * V
        dist[src] = 0
        
        for _ in range(k + 1):
            temp = dist[:]
            updated = False
            for u, v, w in edges:
                if dist[u] != INF and dist[u] + w < temp[v]:
                    temp[v] = dist[u] + w
                    updated = True
            dist = temp
            if not updated:
                break
        return -1 if dist[dst] == INF else int(dist[dst])