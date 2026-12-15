class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows=len(board)
        columns=len(board[0])

        def dfs(r,c):
            if (r<0 or r==rows or c<0 or
             c==columns or board[r][c]!="O"):
                return
            board[r][c]="T"
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        for r in range (rows):
            if board[r][0] == "O":
                dfs(r,0)
            if board[r][columns-1]=="O":
                dfs(r,columns-1)
        
        for c in range (columns):
            dfs(0,c)
            dfs(rows-1,c)
        
        for r in range (rows):
            for c in range (columns):
                if board[r][c]=="O":
                    board[r][c]="X"
            
        for r in range (rows):
            for c in range (columns):
                if board[r][c]=="T":
                    board[r][c]="O"





