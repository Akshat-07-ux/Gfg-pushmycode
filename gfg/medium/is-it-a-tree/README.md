# Graph is Tree or Not

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph with **V** vertices numbered from **0** to **V - 1** and an edge list **edges[][]**, where each edge is represented as [u, v], indicating an edge between vertices u and v, check whether the graph is a tree.

Return true if the graph is a tree; otherwise, return false.

 **Note:** The input graph can have self-loops and multiple edges.

 **Examples:** 

```
Input: V = 4, edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
 
Output: false
Explanation: The graph contains a cycle, therefore it is not a tree.

``` ```
Input: V = 4, edges = [[0, 1], [1, 2], [2, 3]]
 
Output: true
Explanation: Every node is connected and the graph has no cycles, so it is a tree.

```

## Solution

**Language:** Python  
**Runtime:** 0.32 s  
**Memory:** N/A  
**Submitted:** 2026-12-17T06:19:06.634Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/is-it-a-tree/1)