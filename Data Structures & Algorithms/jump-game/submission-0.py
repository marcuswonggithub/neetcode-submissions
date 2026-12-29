class Solution:
    def canJump(self, nums: List[int]) -> bool:

        dp = [None] * len(nums)
        def dfs(i):
            if i == len(nums)-1:
                return True
            if dp[i] is not None:
                return dp[i]
            
            if nums[i] == 0:
                dp[i] = False
                return False
            
            for j in range (1,nums[i]+1):
                if dfs(i+j):
                    dp[i] = True
                    return True
            dp[i] = False
            return False
        
        return dfs(0)

            
            