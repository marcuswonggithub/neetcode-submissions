class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        dp = [[-1] * (amount+1) for _ in range(n+1)]

        def dfs(i, a):
            if a == 0:
                return 1

            if a<0 or i >= n:
                return 0
            if dp[i][a] != -1:
                return dp[i][a]
            
            total = 0
            total = dfs(i, a-coins[i]) + dfs(i+1, a)
            
            dp[i][a] = total

            return dp[i][a]
        
        return dfs(0,amount)
        
    
            

          

          