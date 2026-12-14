class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows=len(grid)
        columns=len(grid[0])
        q=deque()
        seen=set()
        def check(r,c):
            if r<0 or r>=rows or c<0 or c>=columns or (r,c) in seen or grid[r][c]==-1:
                return
            q.append([r,c])
            seen.add((r,c))

        for r in range(rows):
            for c in range(columns):
                if grid[r][c]==0:
                    q.append([r,c])
                    seen.add((r,c))
        distance=0
        while q:
            for i in range (len(q)):
                r,c = q.popleft()
                print(distance)
                grid[r][c]=distance
                check(r+1,c)
                check(r-1,c)
                check(r,c+1)
                check(r,c-1)
            distance+=1
            


