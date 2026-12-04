class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache=[-1]*n

        def dfs(i):
            # reached or passed top
            if i >= n:
                return 0
            if cache[i] != -1:
                return cache[i]
            # normal transition
            cache[i] = cost[i] + min(dfs(i + 1), dfs(i + 2)) 
            return cache[i]

        # can start from step 0 or step 1
        return min(dfs(0), dfs(1))