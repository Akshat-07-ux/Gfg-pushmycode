# Minimum Height Roots

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph with tree characteristics, consisting of  **V**  vertices numbered from  **0**  to **V-1**, represented by an adjacency list  **adj[][]**, where adj[u] contains all vertices connected to vertex u.

Any vertex can be chosen as the root of the tree. Find all the vertices that, when chosen as the root, result in the minimum possible height of the tree.

 **Note:**  The height of a rooted tree is defined as the maximum number of edges on the path from the root to any leaf node. Return the resulting vertices in any order.

 **Examples:** 

```
Input: adj[][] = [[2], [2], [0, 1, 3], [2, 4], [3]]
   
Output: [2, 3]
Explanation: If we choose vertices 2 or 3 as the root, the resulting tree has the minimum possible height, which is 2.
  

```

```
Input: adj[][] = [[1, 2, 3], [0], [0], [0]]
   
Output: [0]
Explanation: Only vertex 0 as root gives the minimum possible height, which is 1.
  
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-12T12:43:18.365Z  

```py
from collections import deque
class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        # Code here
        n = len(adj)
        if n == 1:
            return [0]
                
        deg = [len(neighbors) for neighbors in adj]
        leaves = deque(i for i in range(n) if deg[i] == 1)
            
        rem = n
        while rem > 2:
            layer_size = len(leaves)
            rem -= layer_size
            for _ in range(layer_size):
                u = leaves.popleft()
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        
                        leaves.append(v)
                            
        return list(leaves)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/minimum-height-roots/1)