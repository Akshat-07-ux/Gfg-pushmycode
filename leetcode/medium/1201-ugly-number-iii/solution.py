import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, bc)

        def count_le(x: int) -> int:
            return (
                x // a + x //b + x // c
                - x // ab - x // bc - x // ac
                + x // abc
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return lo


        