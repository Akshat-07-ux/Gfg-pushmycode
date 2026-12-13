class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        # code here
        n = len(adj)
        state = [0] * n
        ans = -1
        
        for start in range(n):
            if state[start] != 0:
                continue
            
            path = []
            pos = {}
            curr = start
            
            while curr != -1 and state[curr] == 0:
                state[curr] = 1
                pos[curr] = len(path)
                path.append(curr)
                curr = adj[curr][0] if adj[curr] else -1
                
            if curr != -1 and state[curr] == 1:
                ans = max(ans, len(path) - pos[curr])
                
            for node in path:
                state[node] = 2
        return ans