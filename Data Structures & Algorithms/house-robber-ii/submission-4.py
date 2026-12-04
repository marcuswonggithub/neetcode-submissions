class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def count(arr):
            rob1=0
            rob2=0
            for n in range (len(arr)):
                t=max(rob1+arr[n],rob2)
                rob1=rob2
                rob2=t
            return t
        if len(nums)==1:
            return nums[0]
        res=max(count(nums[1:]),count(nums[:-1]))

        return res