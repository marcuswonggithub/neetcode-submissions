class Solution:
    def binary_search(self,l: int, t: int, nums: List[int], target: int) -> int:
        if l>t:
            return -1
        m=l+(t-l)//2
        if nums[m]>target:
            return self.binary_search(l,m-1,nums,target)
        if nums[m]<target:
            return self.binary_search(m+1,t,nums,target)

        return m



    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(0,len(nums)-1,nums,target)
