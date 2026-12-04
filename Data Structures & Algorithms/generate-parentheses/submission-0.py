class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]

        def backtrack(front,back,cur):
            if front==back==n:
                res.append(cur)
                return

            if(front<n):
                cur+="("
                backtrack(front+1,back,cur)
                cur=cur[:-1]
            
            if(front>back):
                cur+=")"
                backtrack(front,back+1,cur)
                cur=cur[:-1]
        
        backtrack(0,0,"")
                
        return res
