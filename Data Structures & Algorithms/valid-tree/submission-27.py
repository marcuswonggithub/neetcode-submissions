class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        cycle = set()
        visited = set()

        if n-1 != len(edges):
            return False

        def dfs(i, prev):
            if i in cycle:
                return False
            if i in visited:
                return True

            cycle.add(i)
            for n in adj[i]:
                if n != prev:
                    if not dfs(n, i):
                        return False
            cycle.remove(i)
            visited.add(i)
            return True
                
        for i in range(n):
            if not dfs(i, -1):
                return False
        return True
