# Count Strongly Connected Components

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a directed graph with  **V**  vertices labeled from  **0**  to  **V - 1**, represented by an adjacency list  **adj[][]**, find the number of strongly connected components (SCCs) in the graph.

A strongly connected component is a maximal set of vertices in which every vertex is reachable from every other vertex in the same set.

 **Examples:** 

```
Input: adj[][] = [[1], [2], [0, 3], [4], [3, 5], []]
Output: 3
Explanation: The strongly connected components are: {0, 1, 2}, {3, 4} and {5}. Therefore, the total number of SCCs is 3.
 
```

```
Input: adj[][] = [[1], [2], [0]]
Output: 1
Explanation: All of the nodes are connected to each other. So, there's only one SCC.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T04:29:42.408Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1)