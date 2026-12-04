class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        num={2:"abc",3:"def",4:"ghi",5:"jkl",6:"mno",7:"pqrs",8:"tuv",9:"wxyz"}
        res=[]
        def dfs(i,s):
            if i==len(digits):
                res.append(s)
                return
            
            for n in num[int(digits[i])]:
                dfs(i+1,s+n)

        dfs(0,"")

        if res[0] == "":
            return []
        return res


            