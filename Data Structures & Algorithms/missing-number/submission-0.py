class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        seen=set(nums)
        for i in range(len(nums)+1):
            if i not in seen:
                return i 
