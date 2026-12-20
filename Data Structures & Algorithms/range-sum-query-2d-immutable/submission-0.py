class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])
        self.prefilledSum = [[0]* (COLS + 1) for r in range(ROWS+1)]

        for r in range(ROWS):
            prefix = 0
            for c in range(COLS):
                prefix += matrix[r][c]
                above = self.prefilledSum[r][c+1]
                self.prefilledSum[r+1][c+1] = prefix + above 
        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1
        bottomRight = self.prefilledSum[row2][col2]
        topRight = self.prefilledSum[row1-1][col2]
        bottomLeft = self.prefilledSum[row2][col1-1]
        topLeft = self.prefilledSum[row1-1][col1-1]
        return bottomRight - topRight - bottomLeft + topLeft


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)