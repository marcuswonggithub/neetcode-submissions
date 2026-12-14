class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        ROWS = len(grid)
        COLUMNS = len(grid[0])

        q = deque()

        for r in range(ROWS):
            for c in range(COLUMNS):
                if grid[r][c] == 2:
                    q.append([r,c])

        def check(r,c):
            if r<0 or c<0 or r==ROWS or c==COLUMNS or grid[r][c]!=1:
                return
            grid[r][c]=2
            q.append([r,c])

        time = 0
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                check(r+1,c)
                check(r-1,c)
                check(r,c+1)
                check(r,c-1)
            if q:
                time+=1
        
        for r in range(ROWS):
            for c in range(COLUMNS):
                if grid[r][c] == 1:
                    return -1
        return time


            
