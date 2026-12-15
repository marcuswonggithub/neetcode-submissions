class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        

        visit = set()
        mp = defaultdict(list)
        for a,b in edges:
            mp[a].append(b) 
            mp[b].append(a)
        
        def dfs(i,prev):
            if i in visit:
                return
            visit.add(i)

            for n in mp[i]:
                if n==prev:
                    continue
                dfs(n,i)
            return
            

        count = 0
        for i in range (n):
            if i not in visit:
                dfs(i,i)
                count += 1
        return count

    
        
