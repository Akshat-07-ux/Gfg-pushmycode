from collections import deque
class Solution:

    def knightInGeekland(self, x: int, y: int, mat: list[list[int]]) -> int:
        """code here"""
        R = len(mat)
        C = len(mat[0])
        pts = []
        seen = {(x, y)}
        q = deque([(x, y)])
        
        moves = [(-2, -1), (-2, 1), (-1, -2), (-1,2), (1, -2), (1, 2),(2, -1), (2,1)]
        
        while q:
            pts.append(sum(mat[r][c] for r, c in q))
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in seen:
                        seen.add((nr, nc)); q.append((nr, nc))
                        
        for i in range(len(pts) - 1, -1, -1):
            if pts[i] and i + pts[i] < len(pts):
                pts[i] += pts[i + pts[i]]
        return max(range(len(pts)), key=lambda i: (pts[i], -i))
