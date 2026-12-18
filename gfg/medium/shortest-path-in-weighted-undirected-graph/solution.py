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
