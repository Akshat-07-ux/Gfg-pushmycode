from bisect import bisect_left, bisect_right
from collections import defaultdict
class RangeFreqQuery:

    def __init__(self, arr: list[int]):
        self.positions = defaultdict(list)
        for i, val in enumerate(arr):
            self.positions[val].append(i)
        

    def query(self, left: int, right: int, value: int) -> int:
        pos = self.positions.get(value)
        if not pos:
            return 0
        return bisect_right(pos, right) - bisect_left(pos, left)
        


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)