class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        dp = {}
        
        def dfs(i, canbuy):
            if i >= len(prices):
                return 0
            if (i, canbuy) in dp:
                return dp[(i, canbuy)]

            if canbuy:
                cooldown = dfs(i+1, True)
                profit = dfs(i+1, False) - prices[i]
            
            else:
                cooldown = dfs(i+1, False)
                profit = dfs(i+2, True) + prices[i]
            
            dp[(i, canbuy)] = max(cooldown, profit)

            return dp[(i, canbuy)]

        return dfs(0, True)
        




                