class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0

        nums=set(nums)
        for i in nums:
            if i-1 in nums:
                continue
            length=0
            while(i in nums):
                length+=1
                i+=1
            longest=max(longest,length)
        return longest
            
