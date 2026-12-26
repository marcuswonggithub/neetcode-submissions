class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [[-1] * n for _ in range (m)]
        grid[m-1][n-1] = 1
        
        def dfs(r,c):
            if r == m or c == n:
                return 0
            if grid[r][c] != -1:
                return grid[r][c]

            bottom = dfs(r+1,c)
            right = dfs(r,c+1)
            grid[r][c] = bottom + right
            return grid[r][c]
        
        return dfs(0,0)




        