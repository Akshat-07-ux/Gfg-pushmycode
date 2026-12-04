import bisect


class SummaryRanges:

    def __init__(self):
        self.intervals: list[list[int]] = []

    def addNum(self, value: int) -> None:
        n = len(self.intervals)
        if n == 0:
            self.intervals.append([value, value])
            return

        # Find the first interval with start > value
        starts = [iv[0] for iv in self.intervals]
        idx = bisect.bisect_right(starts, value)

        left_merges = idx > 0 and self.intervals[idx - 1][1] + 1 >= value
        right_merges = idx < n and self.intervals[idx][0] - 1 <= value

        if left_merges and right_merges:
            self.intervals[idx - 1][1] = self.intervals[idx][1]
            self.intervals.pop(idx)
        elif left_merges:
            self.intervals[idx - 1][1] = max(self.intervals[idx - 1][1], value)
        elif right_merges:
            self.intervals[idx][0] = min(self.intervals[idx][0], value)
        else:
            self.intervals.insert(idx, [value, value])

    def getIntervals(self) -> list[list[int]]:
        return self.intervals


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()