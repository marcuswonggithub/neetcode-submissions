class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i=0
        r=len(nums)-1

        while i<=r:
            m=i+(r-i)//2

            if nums[m]<target:
                i=m+1
            elif nums[m]>target:
                r=m-1
            else:
                return m
        
        return -1



