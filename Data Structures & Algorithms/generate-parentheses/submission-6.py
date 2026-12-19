class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        def dfs(op, close, bracket):
            if op + close == 2 * n:
                res.append(bracket)
            
            if op < n: 
                dfs(op+1, close, bracket + "(")
            
            if close<op:
                dfs(op, close+1, bracket + ")")
        
        dfs(0,0,"")

        return res
