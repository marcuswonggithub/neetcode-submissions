class Solution:
    def jump(self, nums: List[int]) -> int:
        l = 0
        r = 0
        count = 0
        while(r<len(nums)-1):
            maxr = 0
            for i in range(l,r+1):
                maxr = max(maxr, i+nums[i])
            l = r+1
            r = maxr
            count+=1
        return count

