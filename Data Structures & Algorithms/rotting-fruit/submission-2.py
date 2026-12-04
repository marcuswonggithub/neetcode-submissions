class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows=len(grid)
        columns=len(grid[0])
        time=0
        fruit=0
        q=deque()

        def check(r,c):
            if (r<0 or r==rows or c<0 or c==columns or grid[r][c]!=1):
                return
            grid[r][c]=2
            q.append([r,c])
            nonlocal fruit
            fruit-=1

        for r in range (rows):
            for c in range (columns):
                if grid[r][c]==1:
                    fruit+=1
                if grid[r][c]==2:
                    q.append([r,c])
                
        
        while q and fruit>0:
            for i in range(len(q)):
                r,c=q.popleft()
                check(r+1,c)
                check(r-1,c)
                check(r,c+1)
                check(r,c-1)
            time+=1
            print(fruit)
        
        return time if fruit==0 else -1

            