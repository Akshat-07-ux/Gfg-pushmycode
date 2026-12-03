class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        if right < 2:
            return [-1, -1]

        is_prime = [True] * (right + 1)
        is_prime[0] = is_prime[1] = False

        p = 2
        while p * p <= right:
            if is_prime[p]:
                for mult in range(p * p, right + 1, p):
                    is_prime[mult] = False
            p += 1

        prev = -1
        best = [-1, -1]
        min_gap = float("inf")

        for x in range(max(2, left), right + 1):
            if is_prime[x]:
                if prev != -1:
                    gap = x - prev
                    if gap < min_gap:
                        min_gap = gap
                        best = [prev, x]
                        if gap <= 2:
                            return best
                prev = x

        return best