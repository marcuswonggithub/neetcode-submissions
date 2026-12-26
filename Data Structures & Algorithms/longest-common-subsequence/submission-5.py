class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        ROWS = len(text1)+1
        COLUMNS = len(text2)+1
        grid = [[-1]*COLUMNS for _ in range (ROWS)]

        for i in range(ROWS):
            grid[i][COLUMNS-1] = 0
        for j in range(COLUMNS):
            grid[ROWS-1][j] = 0


        for r in range(ROWS-2,-1,-1):
            for c in range(COLUMNS-2,-1,-1):
                if text1[r] == text2[c]:
                    grid[r][c] = 1 + grid[r+1][c+1]
                else:
                    grid[r][c] = max(grid[r+1][c], grid[r][c+1])
        return grid[0][0]


        # def dfs(r,c):

        #     if grid[r][c] != -1:
        #         return grid[r][c]
        
        #     if text1[r] == text2[c]:
        #         grid[r][c] = 1 + dfs(r+1,c+1)
            
        #     else:
        #         grid[r][c] = max(dfs(r+1,c),dfs(r,c+1))
    
        #     return grid[r][c]
        
        # return dfs(0,0)
      
            



   