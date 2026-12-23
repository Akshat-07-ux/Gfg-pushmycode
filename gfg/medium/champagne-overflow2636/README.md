# Water Overflow

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given three integers **k**, **r**, and **c**, where k represents the number of units of water poured into the topmost glass of a triangular arrangement of glasses, r represents the row number, and c represents the position of the glass within that row (both using 1-based indexing), determine the amount of water present in the cth glass of the rth row after all the water has settled.

Each glass has a capacity of 1 unit. If a glass receives more than 1 unit of water, it retains exactly 1 unit, and the excess water is split equally between the two glasses directly below it—the bottom-left and bottom-right glasses. Assume that the triangular arrangement contains enough rows so that all overflowing water can be accommodated.

Return the amount of water present in the specified glass.

 **Examples:** 

```
Input: k = 3, r = 2, c = 1
Output: 1.000000
Explanation: After the first glass, 2 units of water will remain and they will spread equally on the two glasses on the second row. Therefore, the glass on the 2nd row and 1st column will have 1 unit of water.
``` ```
Input: k = 3, r = 2, c = 2
Output: 1.000000
Explanation: After the first glass, 2 units of water will remain and they will spread equally on the two glasses on the second row. Therefore, the glass on the 2nd row and 2nd column will have 1 unit of water.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T06:07:58.865Z  

```py
class Solution:
    def waterOverflow(self, k: int, r: int, c: int) -> float:
        # code here
        row = [float(k)]
        
        for i in range(1, r):
            nxt = [0.0] * (i + 1)
            for j, amt in enumerate(row):
                if amt > 1.0:
                    half = (amt - 1.0) / 2.0
                    nxt[j] += half
                    nxt[j + 1] += half
                    
            row = nxt
            
        return min(1.0, row[c - 1])
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/champagne-overflow2636/1)