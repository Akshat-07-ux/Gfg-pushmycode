# Count Paths Between Two Vertices

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a Directed Acyclic Graph (DAG) with  **V** vertices numbered from  **0**  to **V - 1**, represented by an adjacency list  **adj[][]**, where adj[i] contains all vertices reachable from vertex i through a directed edge.

You are also given two vertices  **u**  and  **v**, count the total number of distinct paths from vertex u to vertex v. If no path exists between vertex u and vertex v, return 0.

 **Note:**  Since the number of distinct paths can be very large, return modulo 109 + 7.

 **Examples:** 

```
Input: adj[][] = [[1, 2, 4], [3, 4], [4], [2], []], u = 0, v = 4
Output: 4
Explanation: 

There are 4 paths from 0 to 4.
0 -> 4
0 -> 1 -> 4
0 -> 2 -> 4
0 -> 1 -> 3 -> 2 -> 4.

```

```
Input: adj[][] = [[1, 3], [2, 3], [3], []], u = 0, v = 3
Output: 3
Explanation:

There are 3 paths from 0 to 3.
0 -> 3
0 -> 1 -> 3
0 -> 1 -> 2 -> 3.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T04:47:02.064Z  

```py
from collections import deque
class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        
        mod = 10**9 + 7
        n = len(adj)
        
        in_deg = [0] * n
        for curr in range(n):
            for nxt in adj[curr]:
                in_deg[nxt] += 1
                
        q = deque(i for i in range(n) if in_deg[i] == 0)
        ways = [0] * n
        ways[u] = 1
        
        while q:
            curr = q.popleft()
            cur_ways = ways[curr]
            for nxt in adj[curr]:
                if cur_ways:
                    ways[nxt] = (ways[nxt] + cur_ways) % mod
                    
                in_deg[nxt] -= 1
                if in_deg[nxt] == 0:
                    q.append(nxt)
                    
        return ways[v] % mod
        
        

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/possible-paths-between-2-vertices-1587115620/1)