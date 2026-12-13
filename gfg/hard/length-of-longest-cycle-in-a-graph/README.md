# Longest Cycle in Special Graph

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a directed special graph where each vertex has at most one outgoing edge, find the length of the longest cycle in the graph.  The graph is given as adjacency list  **adj[][]**.

Return -1 if the graph contains no cycle.

 **Examples:** 

```
Input: adj[][] = [[5], [0], [4], [1], [6], [6], [3]]

Output: 5
Explanation: The longest cycle in the graph is: 0 -> 5 -> 6 -> 3 -> 1 -> 0.The cycle contains 5 distinct vertices, so its length is 5.
```

```
Input: adj[][] = [[1], [2], [3], [0], [1], [4], [2], [6]]

Output: 4
Explanation: The longest cycle in the graph is: 0 -> 1 -> 2 -> 3 -> 0. Therefore, the longest cycle has length 4.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-13T06:33:56.251Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/length-of-longest-cycle-in-a-graph/1)