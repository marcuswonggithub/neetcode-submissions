class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        ans = []
        def dfs(i,total):
            if total == target:
                res.append(ans.copy())
                return
            if i == len(candidates) or total>target:
                return
            
            
            ans.append(candidates[i])
            total += candidates[i]
            dfs(i+1,total)
            ans.pop()
            total -= candidates[i]
            while (i+1<len(candidates) and candidates[i+1]== candidates[i]):
                i+=1
            dfs(i+1,total)

        dfs(0,0)
    
        return res