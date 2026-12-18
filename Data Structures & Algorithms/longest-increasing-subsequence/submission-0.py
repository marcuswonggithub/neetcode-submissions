class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = []
        for n in nums:
            if res == []:
                res.append(n)
            elif res and n>res[-1]:
                res.append(n)
            else:
                l = 0
                r = len(res)-1
                while(l<=r):
                    k = l+(r-l)//2
                    if res[k] >= n:
                        Idx = k
                        r = k-1
                    else:
                        l = k+1
                res[Idx] = n
            print(res)
        return len(res)
