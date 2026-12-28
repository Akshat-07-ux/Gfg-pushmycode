# Minimum Lights to Illuminate a Road

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `lights` of length `n`, representing positions 0 through `n - 1` on a road.

For each position `i`:

- If `lights[i] = v`, where `v > 0`, there is a working bulb at position `i` that **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`, inclusive.
- If `lights[i] = 0`, there is no working bulb at position `i`.

A position is **visible** if it is illuminated by **at least** one working bulb.

You may install **additional** bulbs at **any** positions. Each additional bulb installed at position `j` **illuminates** positions from `max(0, j - 1)` to `min(n - 1, j + 1)`, inclusive.

Return the minimum number of additional bulbs required to make **every** position on the road visible.

 

Original
Python3
 **Example 1:** 

 **Input:** lights = [0,0,0,0]

 **Output:** 2

 **Explanation:** 

One optimal placement is:

- Install an additional bulb at position 1, illuminating positions `[0, 1, 2]`.
- Install an additional bulb at position 3, illuminating positions `[2, 3]`.

Therefore, the minimum number of additional bulbs required is 2.

 **Example 2:** 

 **Input:** lights = [0,0,0,2,0]

 **Output:** 1

 **Explanation:** 

- Since `lights[3] = 2`, the working bulb at position 3 illuminates positions `[1, 2, 3, 4]`.
- Installing an additional bulb at position 1 illuminates positions `[0, 1, 2]`, making every position visible.
- Therefore, the minimum number of additional bulbs required is 1.

 

 **Constraints:** 

- `1 <= n == lights.length <= 105`
- `0 <= lights[i] <= n`

## Solution

**Language:** Python  
**Runtime:** 283 ms (beats 48.21%)  
**Memory:** 37.5 MB (beats 22.32%)  
**Submitted:** 2026-12-28T09:09:44.292Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/)