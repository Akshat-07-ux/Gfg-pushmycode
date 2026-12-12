from collections import deque
class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        # Code here
        n = len(adj)
        if n == 1:
            return [0]
                
        deg = [len(neighbors) for neighbors in adj]
        leaves = deque(i for i in range(n) if deg[i] == 1)
            
        rem = n
        while rem > 2:
            layer_size = len(leaves)
            rem -= layer_size
            for _ in range(layer_size):
                u = leaves.popleft()
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        
                        leaves.append(v)
                            
        return list(leaves)