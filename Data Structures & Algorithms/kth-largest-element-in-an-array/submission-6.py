class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        s=len(nums)-k
        l=0
        r=len(nums)-1
        def quickselect(l,r):
            p=l
            for i in range(l,r):
                if nums[i]<=nums[r]:
                    nums[i],nums[p]=nums[p],nums[i]
                    p+=1
            nums[r],nums[p]=nums[p],nums[r]

            if s==p:
                return nums[p]
            elif s>p:
                return quickselect(p+1,r)
            else:
                return quickselect(l,p-1)

        return quickselect(l,r)
