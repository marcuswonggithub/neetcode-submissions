class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows=len(grid)
        columns=len(grid[0])
        q=deque()
        seen=set()

        for r in range(rows):
            for c in range(columns):
                if grid[r][c]==0:
                    q.append([r,c])

        distance=0
        while q:
            for i in range (len(q)):
                r,c = q.popleft()
                if r<0 or r>=rows or c<0 or c>=columns or (r,c) in seen or grid[r][c]==-1:
                    continue
                seen.add((r,c))
                grid[r][c]=distance
                q.append([r+1,c])
                q.append([r-1,c])
                q.append([r,c+1])
                q.append([r,c-1])
            distance+=1
            


  