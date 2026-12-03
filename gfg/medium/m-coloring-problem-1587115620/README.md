# M-Coloring Problem

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph consisting of  **V**  vertices numbered from 0 to V - 1, represented by an adjacency list  **adj[][]**, and an integer  **m**, check whether the graph can be colored using at most  **m different colors**  such that no two adjacent vertices have the same color.

 **Note:**  The graph may be connected or disconnected.

 **Examples:** 

```
Input: adj[][] = [[1, 3, 2], [0, 3], [3, 0], [1, 2, 0]], m = 3
Output: true
Explanation: It is possible to color the given graph using 3 colors, for example, one of the possible ways vertices can be colored as follows:

Vertex 0: Color 1
Vertex 1: Color 2
Vertex 2: Color 2
Vertex 3: Color 3

```

```
Input: adj[][] = [[1, 2], [0, 2], [0, 1]], m = 2
Output: false
Explanation: It is not possible to color the given graph using only 2 colors because vertices 0, 1, and 2 form a triangle.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:31:21.045Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1)