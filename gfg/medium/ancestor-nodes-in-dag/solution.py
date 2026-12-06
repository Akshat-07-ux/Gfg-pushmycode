class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        # Code here
        n = len(adj)
        rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)
                
        ans = []
        
        for start in range(n):
            seen = set()
            stack = list(rev[start])
            while stack:
                curr = stack.pop()
                if curr not in seen:
                    seen.add(curr)
                    stack.extend(rev[curr])
            ans.append(sorted(seen))
            
        return ans