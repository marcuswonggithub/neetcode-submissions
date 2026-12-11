class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        check=set(nums)
        for i in nums:
            if i-1 in check:
                continue
            count=0
            while(i in check):
                count+=1
                i+=1
            longest=max(longest,count)
        return longest
                
            
            
            
               