class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        res = []
        mp = {"2": "abc", 
              "3": "def", 
              "4": "ghi",
              "5": "jkl",
              "6": "mno",
              "7": "pqrs",
              "8": "tuv",
              "9": "wxyz"}

        # for num in mp[digits[0]]:
        #     print(num)
        def dfs(i, s):

            if i == len(digits):
                res.append(s)
                return
            
            for num in mp[digits[i]]:
                dfs(i+1, s+num)

        dfs(0, "")

        return [] if res[0] == "" else res
                
            




        