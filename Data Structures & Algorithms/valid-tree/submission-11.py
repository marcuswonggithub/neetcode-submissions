class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graphmap={i:[] for i in range (n)}
        
        for a,b in edges:
            graphmap[a].append(b)
            graphmap[b].append(a)
        print(graphmap)
        visit=set()
        if edges==[]:
            return True
        if len(edges)>(n-1):
            return False
        def dfs(node,previous):
            if node in visit:
                return False
            if graphmap[node]==[]:
                return False
            visit.add(node)
            for n in graphmap[node]:
                if n==previous:
                    continue
                if not dfs(n,node):
                    return False
            return True
        
        return dfs(0, -1) and len(visit) == n
        
