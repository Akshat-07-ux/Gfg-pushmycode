# Graph Diameter

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected connected graph with V vertices numbered from  **0**  to  **V - 1**, represented as an adjacency list  **adj[][]**, where adj[u] contains all vertices directly connected to vertex u.

Find the diameter of the graph. Diameter of a graph is the number of edges in the longest path between any two vertices in the graph.

 **Note:**  The graph does not contain any cycles.

 **Examples:** 

```
Input: adj[][] = [[1, 4], [0, 3, 2], [1, 5], [1], [0], [2]]
    
Output: 4
Explanation: The longest path in the graph is from vertices 4 to vertices 5 (4 -> 0 -> 1 -> 2 -> 5).

```

```
Input: adj[][] = [[2, 4, 3], [3, 6], [0], [0, 1, 5], [0], [3], [1]]
    
Output: 4
Explanation: The longest path in the graph is from vertices 2 to vertices 6 (2 -> 0 -> 3 -> 1 -> 6).
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-11T06:04:48.665Z  

```py
from collections import deque
class Solution:
    def diameter(self, adj: list) -> int:
        # Code here
        n = len(adj)
        
        def bfs(start):
            dist =[-1] * n
            dist[start] = 0
            q = deque([start])
            far_node = start
            
            while q:
                curr = q.popleft()
                if dist[curr] > dist[far_node]:
                    far_node = curr
                    
                for nxt in adj[curr]:
                    if dist[nxt] == -1:
                        dist[nxt] = dist[curr] + 1
                        q.append(nxt)
                        
            return far_node, dist[far_node]
            
        u, _ = bfs(0)
        _, max_dist = bfs(u)
        return max_dist
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/diameter-of-a-graph/1)