class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        first_row_zero = any(matrix[0][c] == 0 for c in range(len(matrix[0])))
        first_col_zero = any(matrix[r][0] == 0 for r in range(len(matrix)))
        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
        for r in range(1, len(matrix)):
            if matrix[r][0] == 0:
                for c in range(1, len(matrix[0])):
                    matrix[r][c] = 0
        for c in range(1, len(matrix[0])):
            if matrix[0][c] == 0:
                for r in range(1, len(matrix)):
                    matrix[r][c] = 0
        if first_row_zero:
            for c in range(len(matrix[0])):
                matrix[0][c] = 0
        if first_col_zero:
            for r in range(len(matrix)):
                matrix[r][0] = 0