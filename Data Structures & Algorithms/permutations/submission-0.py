class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms=[[]]
        for n in nums:
            newperms=[]
            for p in perms:
                for i in range(len(p)+1):
                    p_copy=p.copy()
                    p_copy.insert(i,n)
                    newperms.append(p_copy)
            perms=newperms
        
        return perms
