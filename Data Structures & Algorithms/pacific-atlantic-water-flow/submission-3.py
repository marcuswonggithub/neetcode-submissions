class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac=set()
        atl=set()
        rows=len(heights)
        columns=len(heights[0])

        def dfs(r,c,visit,prevVal):
            if (r<0 or r==rows or c<0 or c==columns or 
            heights[r][c]<prevVal or (r,c) in visit):
                return
            visit.add((r,c))
            dfs(r+1,c,visit,heights[r][c])
            dfs(r-1,c,visit,heights[r][c])
            dfs(r,c+1,visit,heights[r][c])
            dfs(r,c-1,visit,heights[r][c])
    
        
        for r in range (rows):
            dfs(r,0,pac,heights[r][0])
            dfs(r,columns-1,atl,heights[r][columns-1])

        for c in range (columns):
            dfs(0,c,pac,heights[0][c])
            dfs(rows-1,c,atl,heights[rows-1][c])

        res=[]
        for r,c in pac:
            if (r,c) in atl:
                res.append([r,c])
        return res
        
