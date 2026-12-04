class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island=0
        rows=len(grid)
        columns=(len(grid[0]))
        direction=[[0,1],[0,-1],[1,0],[-1,0]]
        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=columns or grid[r][c]=="0":
                return
            grid[r][c]="0"
            for a,b in direction:
                dfs(r+a,c+b)


        for r in range(rows):
            for c in range(columns):
                if grid[r][c]=="1":
                    dfs(r,c)
                    island+=1
        return island