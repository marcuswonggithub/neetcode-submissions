class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows=len(grid)
        columns=len(grid[0])
        size=0
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        if not grid:
            return 0
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=columns or grid[r][c]==0:
                return 0
            else:
                grid[r][c]=0
                res=1
            
            for dr,dc in directions:
                nr,nc=r+dr,c+dc
                res+=dfs(nr,nc)
            return res 

        for r in range(rows):
            for c in range(columns):
                if grid[r][c]==1:
                    size=max(size,dfs(r,c))
        return size