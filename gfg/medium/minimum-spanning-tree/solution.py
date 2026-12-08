import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        n = len(adj)
        seen = [False] * n
        pq = [(0, 0)]
        mst_cost = 0
        used_nodes = 0
        
        while pq and used_nodes < n:
            w, u = heapq.heappop(pq)
            if seen[u]:
                continue
            
            seen[u] = True
            mst_cost += w
            used_nodes += 1
            
            for v, edge_w in adj[u]:
                if not seen[v]:
                    heapq.heappush(pq, (edge_w, v))
        return mst_cost