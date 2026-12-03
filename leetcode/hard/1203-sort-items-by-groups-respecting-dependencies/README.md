# Sort Items by Groups Respecting Dependencies

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

There are `n` items each belonging to zero or one of `m` groups where `group[i]` is the group that the `i`-th item belongs to and it's equal to `-1` if the `i`-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.

Return a sorted list of the items such that:

- The items that belong to the same group are next to each other in the sorted list.
- There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).

Return any solution if there is more than one solution and return an  **empty list**  if there is no solution.

 

Original
Python3
 **Example 1:** 

```
Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
Output: [6,3,4,1,5,2,0,7]

```

 **Example 2:** 

```
Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
Output: []
Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.

```

 

 **Constraints:** 

- 1 <= m <= n <= 3 * 104
- group.length == beforeItems.length == n
- -1 <= group[i] <= m - 1
- 0 <= beforeItems[i].length <= n - 1
- 0 <= beforeItems[i][j] <= n - 1
- i != beforeItems[i][j]
- beforeItems[i] does not contain duplicates elements.

## Solution

**Language:** Python  
**Runtime:** 90 ms (beats 38.49%)  
**Memory:** 42 MB (beats 33.21%)  
**Submitted:** 2026-12-03T06:13:08.441Z  

```py
from collections import defaultdict, deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        item_adj = [[] for _ in range(n)]
        item_in = [0] * n

        group_adj = [[] for _ in range(next_group)]
        group_in = [0] * next_group
        seen_group_edges = set() 

        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_in[curr] += 1

                g_prev = group[prev]
                if g_prev != g_curr and (g_prev, g_curr) not in seen_group_edges:
                    seen_group_edges.add((g_prev, g_curr))
                    group_adj[g_prev].append(g_curr)
                    group_in[g_curr] += 1

        def topo_sort(adj, indeg, count):
            q = deque(i for i in range(count) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == count else []

        sorted_items = topo_sort(item_adj, item_in, n)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(group_adj, group_in, next_group)

        if not sorted_groups:
            return []

        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        ans = []
        for g in sorted_groups:
            ans.extend(grouped_items[g])

        return ans






        
```

---

[View on LeetCode](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/)