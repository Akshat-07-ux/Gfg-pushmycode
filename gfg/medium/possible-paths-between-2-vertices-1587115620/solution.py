from collections import deque
class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        
        mod = 10**9 + 7
        n = len(adj)
        
        in_deg = [0] * n
        for curr in range(n):
            for nxt in adj[curr]:
                in_deg[nxt] += 1
                
        q = deque(i for i in range(n) if in_deg[i] == 0)
        ways = [0] * n
        ways[u] = 1
        
        while q:
            curr = q.popleft()
            cur_ways = ways[curr]
            for nxt in adj[curr]:
                if cur_ways:
                    ways[nxt] = (ways[nxt] + cur_ways) % mod
                    
                in_deg[nxt] -= 1
                if in_deg[nxt] == 0:
                    q.append(nxt)
                    
        return ways[v] % mod
        
        
