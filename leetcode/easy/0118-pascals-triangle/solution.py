class Solution:
    def generate(self, numRows: int) -> list[list[int]]:

        triangle = [[1]]

        for r in range(1, numRows):
            prev = triangle[-1]
            row = [1]
            for j in range(1, r):
                row.append(prev[j - 1] + prev[j])

            row.append(1)
            triangle.append(row)
        return triangle
        