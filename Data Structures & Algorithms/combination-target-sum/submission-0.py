class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        combi=[]
        def dfs(i,total):
            if total==target:
                res.append(combi.copy())
                return
            if total>target or i==len(nums):
                return

            combi.append(nums[i])
            dfs(i,total+nums[i])

            combi.pop()
            dfs(i+1,total)

        dfs(0,0)

        return res
                