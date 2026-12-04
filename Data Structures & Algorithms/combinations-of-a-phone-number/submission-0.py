class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        num={2:"abc",3:"def",4:"ghi",5:"jkl",6:"mno",7:"pqrs",8:"tuv",9:"wxyz"}
        res=[]
        def dfs(i,com):
            if i==len(digits):
                res.append(com)
                return
            
            for d in num[int(digits[i])]:
                dfs(i+1,com+d)
        if digits:        
            dfs(0,"")
        return res