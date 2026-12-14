# Count Fertile Pyramids in a Land

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

A farmer has a  **rectangular grid**  of land with `m` rows and `n` columns that can be divided into unit cells. Each cell is either  **fertile**  (represented by a `1`) or  **barren**  (represented by a `0`). All cells outside the grid are considered barren.

A  **pyramidal plot**  of land can be defined as a set of cells with the following criteria:

- The number of cells in the set has to be greater than 1 and all cells must be fertile.
- The apex of a pyramid is the topmost cell of the pyramid. The height of a pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r <= i <= r + h - 1 and c - (i - r) <= j <= c + (i - r).

An  **inverse pyramidal plot**  of land can be defined as a set of cells with similar criteria:

- The number of cells in the set has to be greater than 1 and all cells must be fertile.
- The apex of an inverse pyramid is the bottommost cell of the inverse pyramid. The height of an inverse pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid, and its height be h. Then, the plot comprises of cells (i, j) where r - h + 1 <= i <= r and c - (r - i) <= j <= c + (r - i).

Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.

Given a  **0-indexed**  `m x n` binary matrix `grid` representing the farmland, return  *the  **total number**  of pyramidal and inverse pyramidal plots that can be found in*  `grid`.

 

Original
Python3
 **Example 1:** 

```
Input: grid = [[0,1,1,0],[1,1,1,1]]
Output: 2
Explanation: The 2 possible pyramidal plots are shown in blue and red respectively.
There are no inverse pyramidal plots in this grid. 
Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.

```

 **Example 2:** 

```
Input: grid = [[1,1,1],[1,1,1]]
Output: 2
Explanation: The pyramidal plot is shown in blue, and the inverse pyramidal plot is shown in red. 
Hence the total number of plots is 1 + 1 = 2.

```

 **Example 3:** 

```
Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
Output: 13
Explanation: There are 7 pyramidal plots, 3 of which are shown in the 2nd and 3rd figures.
There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
The total number of plots is 7 + 6 = 13.

```

 

 **Constraints:** 

- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 1000
- 1 <= m * n <= 105
- grid[i][j] is either 0 or 1.

## Solution

**Language:** Python  
**Runtime:** 184 ms (beats 55.20%)  
**Memory:** 23.2 MB (beats 31.20%)  
**Submitted:** 2026-12-14T06:41:38.468Z  

```py
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:

        def count_one(mat: list[list[int]]) -> int:
            rows, cols = len(mat), len(mat[0])
            dp = [row[:] for row in mat]
            total = 0


            for r in range(rows -2, -1, -1):
                for c in range(1, cols - 1):
                    if dp[r][c]:
                        best = min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c+1])

                        dp[r][c] = best + 1
                        total += best

            return total
        return count_one(grid) + count_one(grid[::-1])
        
```

---

[View on LeetCode](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/)