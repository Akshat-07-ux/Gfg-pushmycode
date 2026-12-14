# Reachable Rooms

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a directed graph with  **n**  rooms and unidirectional gates represented by a 2D array  **gates[][]**, where each gate connects one room to another, find the number of rooms that are reachable from all other rooms.

A room is considered  **reachable**  from another room if there exists a direct gate or a path consisting of one or more gates connecting them.

Return the total number of rooms that can be reached from every other room.

 **Examples:** 

```
Input: n = 5, gates[][] = [[1, 2], [2, 3], [3, 4], [4, 3], [5, 4]]
Output: 2
Explanation: Vertices 3 and 4 are reachable from all rooms.
 
Rooms 3 and 4 form a cycle, so each of them is reachable from the other. Also, rooms 1, 2, and 5 can reach this group of rooms. 
```

```
Input: n = 2, gates[][] = [[1, 2]]
Output: 1
Explanation: There is a directed gate from room 1 to room 2. Therefore, room 2 is reachable from every other room, whereas room 1 is not reachable from room 2. Hence, the answer is 1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-14T06:30:00.725Z  

```py
class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]
        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * (n + 1)
        order = []

        for start in range(1, n + 1):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, 0)]
            while stack:
                node, idx = stack[-1]
                if idx < len(adj[node]):
                    stack[-1] = (node, idx + 1)
                    nxt = adj[node][idx]
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, 0))
                else:
                    order.append(node)
                    stack.pop()

        comp = [-1] * (n + 1)
        comp_sizes = []

        for start in reversed(order):
            if comp[start] != -1:
                continue
            cid = len(comp_sizes)
            comp[start] = cid
            size = 0
            stack = [start]
            while stack:
                node = stack.pop()
                size += 1
                for prev in rev[node]:
                    if comp[prev] == -1:
                        comp[prev] = cid
                        stack.append(prev)
            comp_sizes.append(size)

        has_outgoing = [False] * len(comp_sizes)
        for u in range(1, n + 1):
            cu = comp[u]
            if has_outgoing[cu]:
                continue
            for v in adj[u]:
                if comp[v] != cu:
                    has_outgoing[cu] = True
                    break

        sinks = [i for i, out in enumerate(has_outgoing) if not out]
        if len(sinks) != 1:
            return 0
        return comp_sizes[sinks[0]]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/kill-captain-america0228/1)