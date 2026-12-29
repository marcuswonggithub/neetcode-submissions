class Solution:
    def jump(self, nums: List[int]) -> int:

        dp = [None] * len(nums)

        def dfs(i):
            if i == len(nums)-1:
                return 0
            if dp[i] is not None:
                return dp[i]
            if nums[i] == 0:
                dp[i] = float("inf")
                return dp[i]
            
            end = min(len(nums), i+nums[i]+1)
            minimum = float("inf")
            for j in range(i+1,end):
                cur = dfs(j)
                if cur < minimum:
                    minimum = cur
            dp[i] = 1 + minimum

            return dp[i]
        return dfs(0)
                





