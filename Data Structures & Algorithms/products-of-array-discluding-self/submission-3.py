class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        contain = [1]*len(nums)
        prefix = 1

        for i in range(len(nums)):
            contain[i] = prefix
            prefix *= nums[i]
        
        postfix = 1

        for i in range(len(nums)-1,-1,-1):
            contain[i] *= postfix
            postfix *= nums[i]
        
        return contain
    
        