class Solution:
    def countBits(self, n: int) -> List[int]:
        dfs = [0] * (n+1)
        for i in range (n+1):
            dfs[i] = dfs[i>>1] + (i & 1)
        return dfs