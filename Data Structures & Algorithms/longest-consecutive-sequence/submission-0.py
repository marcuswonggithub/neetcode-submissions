class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums= set(nums)
        longest=0
        for i in nums:
            if i-1 in nums:
                continue
            j=i
            length=0
            while(j in nums):
                length+=1
                j+=1
            longest=max(longest,length)
        return longest
            
