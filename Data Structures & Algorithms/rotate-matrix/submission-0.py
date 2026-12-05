
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #Transpose flip rows and columns
        n = len(matrix)
        for row in range(n):
            for col in range(row + 1, n):
                matrix[row][col], matrix[col][row] = (matrix[col][row],matrix[row][col])
        for row in matrix:
            #Reverse each row
            row.reverse()