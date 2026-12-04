class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def dfs(string,openb,closeb):
            if len(string)==2*n:
                res.append(string)
                return
            if openb<n:
                dfs(string+"(",openb+1,closeb)
            if closeb<openb and closeb<n:
                dfs(string+")",openb,closeb+1)
        dfs("",0,0)
        return res


