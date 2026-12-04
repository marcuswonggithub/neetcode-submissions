class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1=0
        rob2=0
        for n in range (len(nums)):
            t=max(rob1+nums[n],rob2)
            rob1=rob2
            rob2=t
        return t
