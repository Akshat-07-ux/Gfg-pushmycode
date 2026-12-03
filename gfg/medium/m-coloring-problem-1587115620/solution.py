class Solution:
    def graphColoring(self, adj, m):
        # code here
        n = len(adj)
        colors = [0] * n
        
        def valid(v, col):
            for u in adj[v]:
                if colors[u] == col:
                    return False
            return True
            
            
        def backtrack(v):
            if v == n:
                return True
                
            for col in range(1, m + 1):
                if valid(v, col):
                    colors[v] = col
                    if backtrack(v + 1):
                        return True
                        
                    colors[v] = 0
                    
            return False
            
        return backtrack(0)