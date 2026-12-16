# Euler Circuit and Path

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

An Eulerian Path is a path in a graph that visits every edge exactly once. An Eulerian Circuit is an Eulerian Path that starts and ends at the same vertex.

Given an undirected graph represented by an adjacency list **adj[][]**, where adj[i] contains all vertices connected to vertex i by an edge, determine whether the graph contains an Eulerian Path or an Eulerian Circuit.

- Return 2 if the graph contains an Eulerian Circuit.
- Return 1 if the graph contains an Eulerian Path but not an Eulerian Circuit.
- Return 0 if the graph contains neither.

 **Examples** 

```
Input: adj[][] = [[1, 2], [0, 2], [0, 1]]

Output: 2
Explanation: Following is an eulerian circuit in the mentioned graph: 1 -> 2 -> 0 -> 1
``` ```
Input: adj[][] = [[1, 2], [0], [0]]

Output: 1
Explanation: Following is an eulerian path in the mentioned graph: 1 -> 0 -> 2
```

## Solution

**Language:** Python  
**Runtime:** 0.19 s  
**Memory:** N/A  
**Submitted:** 2026-12-16T05:46:25.990Z  

```py
from collections import deque
class Solution:
	def isEulerCircuit(self, adj):
		# code here
		
		n = len(adj)
		odd_count = 0
		start_node = -1
		
		for i in range(n):
		    deg = len(adj[i])
		    if deg > 0 and start_node == -1:
		        start_node = i
		    if deg % 2 == 1:
		        odd_count += 1
		        
		if start_node == -1:
		    return 2
		    
		    
		visited = [False] * n
		visited[start_node] = True
		q = deque([start_node])
		
		while q:
		    u = q.popleft()
		    for v in adj[u]:
		        if not visited[v]:
		            visited[v] = True
		            q.append(v)
		            
		for i in range(n):
		    if len(adj[i]) > 0 and not visited[i]:
		        return 0
		        
		if odd_count == 0:
		    return 2
		if odd_count == 2:
		    return 1
		return 0
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/euler-circuit-and-path/1)