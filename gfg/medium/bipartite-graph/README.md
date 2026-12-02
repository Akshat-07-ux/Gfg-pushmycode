# Bipartite Graph

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph represented by an adjacency list **adj[][]**, check whether the graph is bipartite or not.

A bipartite graph is a graph whose vertices can be colored using two colors such that no two adjacent vertices have the same color. Equivalently, the vertices can be divided into two disjoint sets such that:

- Every edge connects a vertex from one set to a vertex in the other set.
- No edge connects two vertices within the same set.

 **Examples:** 

```
Input: adj[][] = [[1], [0, 2], [1]]

Output: true
Explanation: The vertices can be colored using two colors such that every pair of adjacent vertices has different colors.
```

```
Input: adj[][] = [[3, 2], [2], [0, 1, 3], [0, 2]]

Output: false 
Explanation: The vertices form a triangle, so it is not possible to color them using two colors without two adjacent vertices having the same color.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T07:26:15.133Z  

```py
from collections import deque
class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        
        n = len(adj)
        color = [-1] * n
        
        for start in range(n):
            if color[start] != -1:
                continue
            
            color[start] = 0
            q = deque([start])
            
            while q:
                u = q.popleft()
                next_color = 1 - color[u]
                
                for v in adj[u]:
                    if color[v] == -1:
                        color[v] = next_color
                        q.append(v)
                        
                    elif color[v] == color[u]:
                        return False
                        
        return True
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/bipartite-graph/1)