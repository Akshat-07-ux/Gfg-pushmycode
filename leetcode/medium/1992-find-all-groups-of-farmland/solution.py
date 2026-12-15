class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        seen = [[False] * cols for _ in range(rows)]
        groups = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 0 or seen[r][c]:
                    continue

                r2 = r
                while r2 + 1 < rows and land[r2 + 1][c] == 1:
                    r2 += 1

                c2 = c
                while c2 + 1 < cols and land[r][c2 + 1] == 1:
                    c2 += 1

                for i in range(r, r2 + 1):
                    for j in range(c, c2 + 1):
                        seen[i][j] = True
                groups.append([r, c, r2, c2])

        return groups