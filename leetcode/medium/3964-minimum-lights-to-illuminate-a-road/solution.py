class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        intervals = []
        for i, radius in enumerate(lights):
            if radius > 0:
                intervals.append((max(0, i - radius), min(n - 1, i + radius)))
        intervals.sort()    

        idx = 0
        best_end = -1
        pos = 0
        added = 0

        while pos < n:
            while idx < len(intervals) and intervals[idx][0] <= pos:
                if intervals[idx][1] > best_end:
                    best_end = intervals[idx][1]
                idx += 1

            if best_end >= pos:
                pos = best_end + 1
            else:
                bulb = min(n - 1, pos + 1)
                added += 1
                pos = bulb + 2

        return added