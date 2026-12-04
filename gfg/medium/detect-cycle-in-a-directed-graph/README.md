# Directed Graph Cycle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a directed graph with  **V**  vertices, numbered from 0 to V - 1, represented by an adjacency list  **adj[][]**, where adj[u] contains all vertices reachable from vertex u through a directed edge, check whether the graph contains a cycle.

Return true if cycle exists, otherwise; return false.

 **Note:** The graph may have multiple connected components. Self-loops are allowed, but repeated edges are not allowed.

 **Examples:** 

```
Input: adj[][] = [[1], [2], [0, 3], []]

Output: true
Explanation: The diagram clearly shows a cycle 0 -> 1 -> 2 -> 0.
```

```
Input: adj[][] = [[1, 2], [2], [3], []]

Output: false
Explanation: The graph does not contain any cycle.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-04T06:45:58.436Z  

```py
class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        n = len(adj)
        state = [0] * n
        
        for start in range(n):
            if state[start] != 0:
                continue
            
            state[start] = 1
            stack = [(start, 0)]
            
            
            while stack:
                node, idx = stack[-1]
                neighbors = adj[node]
                
                
                if idx < len(neighbors):
                    stack[-1] = (node, idx + 1)
                    nxt = neighbors[idx]
                    
                    if state[nxt] == 1:
                        return True
                        
                    if state[nxt] == 0:
                        state[nxt] = 1
                        stack.append((nxt, 0))
                        
                else:
                    state[node] = 2
                    stack.pop()
        return False
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1)