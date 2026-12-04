class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        column=len(matrix[0])
        row=len(matrix)

        r=(column*row)-1
        l=0
        while l<=r:
            m=l+(r-l)//2
            r_num=m//column
            c_num=m%column
            number=matrix[r_num][c_num]
            if target==number:
                return True
            if target>number:
                l=m+1
            if target<number:
                r=m-1
        
        return False


