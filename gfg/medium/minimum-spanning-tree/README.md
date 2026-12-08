# Minimum Spanning Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected, weighted, and connected graph represented by an adjacency list  **adj[][][]**, where adj[u] contains pairs [v, w] representing an edge between vertices  **u**  and  **v**  with weight  **w**.

A Minimum Spanning Tree (MST) is a subset of edges that connects all vertices of the graph without forming any cycle and has the minimum possible total edge weight.

Find the total weight of the Minimum Spanning Tree (MST) using Prim's Algorithm.

 **Examples:** 

```
Input: adj[][][] = [[[1, 5], [2, 1]], [[0, 5], [2, 3]], [[0, 1], [1, 3]]]
 
Output: 4
Explanation:

The MST contains edges (0, 2) with weight 1 and (1, 2) with weight 3. The total weight is 1 + 3 = 4.
```

```
Input: adj[][][] = [[[1, 5]], [[0, 5]]]

 

Output: 5 
Explanation: Only one Spanning Tree is possible which has a weight of 5.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T05:53:43.853Z  

```py
import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        n = len(adj)
        seen = [False] * n
        pq = [(0, 0)]
        mst_cost = 0
        used_nodes = 0
        
        while pq and used_nodes < n:
            w, u = heapq.heappop(pq)
            if seen[u]:
                continue
            
            seen[u] = True
            mst_cost += w
            used_nodes += 1
            
            for v, edge_w in adj[u]:
                if not seen[v]:
                    heapq.heappush(pq, (edge_w, v))
        return mst_cost
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-spanning-tree/1)