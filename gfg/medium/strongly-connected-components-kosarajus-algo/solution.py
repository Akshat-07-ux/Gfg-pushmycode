class Solution:
    def countSCC(self, adj):
        # code here
        n = len(adj)
        if n == 0:
            return 0
            
        visited = [False] * n
        order = []
        
        for start in range(n):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, 0)]
            
            while stack:
                node, idx = stack[-1]
                neighbors = adj[node]
                if idx < len(neighbors):
                    stack[-1] = (node, idx + 1)
                    nxt = neighbors[idx]
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, 0))
                        
                else:
                    order.append(node)
                    stack.pop()
                    
        rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)
                
        seen = [False] * n
        scc_count = 0
        
        for start in reversed(order):
            if seen[start]:
                continue
            scc_count += 1
            seen[start] = True
            stk = [start]
            
            while stk:
                cur = stk.pop()
                for nxt in rev[cur]:
                    if not seen[nxt]:
                        seen[nxt] = True
                        stk.append(nxt)
                        
        return scc_count