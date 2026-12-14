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
        