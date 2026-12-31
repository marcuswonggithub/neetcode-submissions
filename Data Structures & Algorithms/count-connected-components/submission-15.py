class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
     
        adj = defaultdict(list)
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
    
        visited = set()

        def dfs(i, prev):
            
            if i in visited:
                return

            visited.add(i)
            for n in adj[i]:
                if n not in visited:
                    dfs(n, i)
                
        count = 0
        for i in range(n):
            if i not in visited:
                count +=1
                dfs(i, -1)

        return count
