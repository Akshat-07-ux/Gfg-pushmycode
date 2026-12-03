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






        