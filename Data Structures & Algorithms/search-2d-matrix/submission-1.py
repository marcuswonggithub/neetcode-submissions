class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        columns=len(matrix[0])
        l=0
        r=rows*columns-1

        while(l<=r):
            m=l+(r-l)//2
            row=m//columns
            column=m%columns
            if matrix[row][column]>target:
                r=m-1
            elif matrix[row][column]<target:
                l=m+1
            else:
                return True
        return False
        