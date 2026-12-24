class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        if sum(nums) % 2 ==1:
            return False

        target = sum(nums)/2
        seen = set()
        seen.add(0)
        
        def dfs(i,seen):
            if target in seen:
                return True
            if i == len(nums):
                return False
            if nums[i] == target:
                return True
            if nums[i] > target:
                return False
            

            newseen = set()
            for n in seen:
                if (n + nums[i]) == target:
                    return True 
                newseen.add(n + nums[i])
                newseen.add(n)
            return dfs(i+1,newseen)
        
        return dfs(0,seen)



        dfs(0)



