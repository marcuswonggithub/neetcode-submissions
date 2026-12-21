class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxv = nums[0]
        minv = nums[0]
        largest = nums[0]


        for i in range (1,len(nums)):
            tmp = maxv
            maxv = max(maxv * nums[i], minv * nums[i], nums[i])
            minv = min(tmp * nums[i], minv * nums[i], nums[i])
            largest = max(largest, maxv)
            
        
        return largest