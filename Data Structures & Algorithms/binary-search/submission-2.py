class Solution:
    def binarysearch(self, s: int, e: int, nums: List[int], target: int):
        if(s>e):
            return -1
        m=s+(e-s)//2
    
        if (nums[m]<target):
            return self.binarysearch(m+1,e,nums,target)
        elif (nums[m]>target):
            return self.binarysearch(s,m-1,nums,target)
        else:
            return m 

    def search(self, nums: List[int], target: int) -> int:
        return self.binarysearch(0,len(nums)-1,nums,target)
