class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        rank = [1] * (n+1)
        parent = [i for i in range (n+1)]
        
        def find(node):
            while(node != parent[node]):
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node
        
        def union(a,b):
            parentA = find(a)
            parentB = find(b)
            if parentA == parentB:
                return True
            if rank[parentA] >= rank[parentB]:
                parent[parentB] = parentA
                rank[parentA] += rank[parentB]
            
            else:
                parent[parentA] = parentB
                rank[parentB] += rank[parentA]
    

        for a,b in edges:
            if union(a,b):
                return [a,b]


        
        
        