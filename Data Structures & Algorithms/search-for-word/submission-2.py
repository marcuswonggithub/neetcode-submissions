class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows=len(board)
        columns=len(board[0])
        seen=set()
        def dfs(i,r,c):
            if i==len(word):
                return True
            if r>=rows or r<0 or c>=columns or c<0 or board[r][c]!=word[i] or (r,c) in seen:
                return False

            seen.add((r,c))
            truth= dfs(i+1,r+1,c) or dfs(i+1,r-1,c) or dfs(i+1,r,c+1) or dfs(i+1,r,c-1)
            seen.remove((r,c))
            return truth

        for a in range(rows):
            for i in range(columns):
                if (dfs(0,a,i)):
                    return True
                
        return False



            
            