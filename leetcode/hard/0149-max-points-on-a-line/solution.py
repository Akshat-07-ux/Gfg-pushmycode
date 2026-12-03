from collections import defaultdict
from math import gcd


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n

        ans = 2

        for i in range(n):
            x1, y1 = points[i]
            slopes = defaultdict(int)
            local_max = 0

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dy = y2 - y1
                dx = x2 - x1

                if dx == 0:
                    slope = (1, 0)
                elif dy == 0:
                    slope = (0, 1)
                else:
                    g = gcd(abs(dy), abs(dx))
                    dy //= g
                    dx //= g
                    if dx < 0:
                        dy, dx = -dy, -dx
                    slope = (dy, dx)

                slopes[slope] += 1
                if slopes[slope] > local_max:
                    local_max = slopes[slope]

            if local_max + 1 > ans:
                ans = local_max + 1

        return ans