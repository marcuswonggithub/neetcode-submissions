class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        size=0
        rows=len(grid)
        columns=(len(grid[0]))
        direction=[[0,1],[0,-1],[1,0],[-1,0]]
        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=columns or grid[r][c]==0:
                return
            grid[r][c]=0
            nonlocal mass
            mass+=1
            for a,b in direction:
                dfs(r+a,c+b)


        for r in range(rows):
            for c in range(columns):
                if grid[r][c]==1:
                    mass=0
                    dfs(r,c)
                    size=max(size,mass)
    
        return size