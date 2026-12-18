# Shortest Path from Source to Destination

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected weighted graph with **V** vertices numbered from **1** to **V**, represented by an adjacency list **adj[][][]**, where adj[u] contains pairs [v, w] representing an undirected edge between vertices **u** and **v** with weight **w**.

You are also given two vertices **src** and **dest**. Find the shortest path from src to dest.

- If multiple shortest paths exist with the same total weight, return the one whose sequence of vertices is lexicographically smallest.
- If no path exists between src and dest, return {-1}.

 **Note:** The graph contains only positive-weighted edges.

 **Examples:** 

```
Input: adj[][][] = [[[2, 2], [4, 1]], [[1, 2], [5, 5], [3, 4]], [[2, 4], [4, 3], [5, 1]], [[1, 1], [3, 3]], [[2, 5], [3, 1]]], src = 1, dest = 5
Output: [1, 4, 3, 5]
Explanation: The shortest path from vertex 1 to vertex 5 is 1 -> 4 -> 3 -> 5 with a total weight of 5.

``` ```
Input: adj[][][] = [[[2, 1], [3, 1]], [[1, 1], [4, 1], [5, 2]], [[1, 1], [4, 1]], [[2, 1], [3, 1], [6, 1]], [[2, 2], [6, 1]], [[4, 1], [5, 1]]], src = 1, dest = 6
Output: [1, 2, 4, 6]
Explanation: There are two shortest paths from 1 to 6 with total weight 3: 1 -> 2 -> 4 -> 6 and 1 -> 3 -> 4 -> 6. 
Since [1, 2, 4, 6] is lexicographically smaller, it is returned.

``` ```
Input: adj[][][] = [[[2, 4]], [[1, 4], [3, 2]], [[2, 2]], [[5, 1]], [[4, 1]]], src = 1, dest = 5
Output: [-1]
Explanation: Since there is no path between vertices 1 and 5, so return [-1].

```

## Solution

**Language:** Python  
**Runtime:** 0.57 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T05:13:25.441Z  

```py
import heapq


class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        dist = [float("inf")] * (n + 1)
        dist[dest] = 0
        pq = [(0, dest)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u - 1]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(pq, (dist[v], v))

        if dist[src] == float("inf"):
            return [-1]

        path, u = [src], src
        while u != dest:
            u = min(v for v, w in adj[u - 1] if dist[v] + w == dist[u])
            path.append(u)
        return path

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1)