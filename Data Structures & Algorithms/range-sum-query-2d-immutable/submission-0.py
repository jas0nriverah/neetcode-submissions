from typing import List


class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        rows = len(matrix)
        cols = len(matrix[0]) if rows else 0
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r, row in enumerate(matrix):
            row_sum = 0
            for c, value in enumerate(row):
                row_sum += value
                self.prefix[r + 1][c + 1] = self.prefix[r][c + 1] + row_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.prefix
        bottom, right = row2 + 1, col2 + 1
        return p[bottom][right] - p[row1][right] - p[bottom][col1] + p[row1][col1]