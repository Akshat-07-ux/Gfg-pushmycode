class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        # code here
        adj = [[] for _ in range(V)]
        for u, v in edges:
            if u == v:
                return False
            adj[u].append(v)
            adj[v].append(u)
            
            
        visited = set()
        
        def dfs(node: int, parent: int) -> bool:
            visited.add(node)
            for nxt in adj[node]:
                if nxt == parent:
                    continue
                if nxt in visited:
                    return False
                if not dfs(nxt, node):
                    return False
            return True
            
        if not dfs(0, -1):
            return False
        return len(visited) == V