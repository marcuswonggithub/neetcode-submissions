class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows=len(board)
        columns=len(board[0])
        seen=set()
        change=[[0,1],[0,-1],[1,0],[-1,0]]
        def dfs(i,r,c):
            if i==len(word):
                return True
            if r<0 or r>=rows or c<0 or c>=columns or board[r][c]!=word[i] or (r,c) in seen:
                return False
            
            seen.add((r,c))
            found=dfs(i+1,r+1,c) or dfs(i+1,r-1,c) or dfs(i+1,r,c+1) or dfs(i+1,r,c-1)
            seen.remove((r,c))
            return found

        
        for r in range (rows):
            for c in range (columns):
                if dfs(0,r,c):
                    return True
        return False