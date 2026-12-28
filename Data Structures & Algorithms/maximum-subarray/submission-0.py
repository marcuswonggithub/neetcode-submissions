class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maximum = nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        
        for i in range (1,len(nums)):
            maximum = max(maximum, dp[i-1] + nums[i], nums[i])
            dp[i] = max(dp[i-1] + nums[i], nums[i])
        return maximum
