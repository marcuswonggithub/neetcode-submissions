class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS = len(matrix)
        COLUMNS = len(matrix[0])
        l = 0
        r = (ROWS * COLUMNS) - 1

        while(l<=r):
            index = l + (r-l)//2
            col = index % COLUMNS
            row = index // COLUMNS
            num = matrix[row][col]
           

            if target < num:
                r = index - 1

            elif target > num:
                l = index + 1

            else:
                return True
        return False