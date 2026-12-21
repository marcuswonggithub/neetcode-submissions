class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [None] * len(s)

        def dfs(i):
            if i == len(s):
                return True 
            if dp[i] == True:
                return True
            if dp[i] == False:
                return False
            
            for w in wordDict:
                if (len(w) <= len(s)-i) and s[i:i+len(w)] == w:
                    if dfs(i+len(w)):
                        dp[i] = True
                        return True
            dp[i] = False
            return False
        
        return dfs(0)