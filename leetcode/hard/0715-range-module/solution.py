from bisect import bisect_left, bisect_right


class RangeModule:

    def __init__(self):
        self.starts = []
        self.ends = []

    def addRange(self, left: int, right: int) -> None:
        lo = bisect_left(self.ends, left)
        hi = bisect_right(self.starts, right)

        new_left = min(left, self.starts[lo]) if lo < hi else left
        new_right = max(right, self.ends[hi - 1]) if lo < hi else right

        self.starts[lo:hi] = [new_left]
        self.ends[lo:hi] = [new_right]

    def queryRange(self, left: int, right: int) -> bool:
        idx = bisect_right(self.starts, left) - 1
        return idx >= 0 and self.ends[idx] >= right

    def removeRange(self, left: int, right: int) -> None:
        lo = bisect_right(self.ends, left)
        hi = bisect_left(self.starts, right)
        if lo >= hi:
            return

        rep_starts = []
        rep_ends = []

        if self.starts[lo] < left:
            rep_starts.append(self.starts[lo])
            rep_ends.append(left)

        if self.ends[hi - 1] > right:
            rep_starts.append(right)
            rep_ends.append(self.ends[hi - 1])

        self.starts[lo:hi] = rep_starts
        self.ends[lo:hi] = rep_ends