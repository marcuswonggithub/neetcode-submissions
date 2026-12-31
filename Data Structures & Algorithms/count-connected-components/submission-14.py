class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range (n)]
        rank = [1] * n
        
        def find(node):
            while(node != parent[node]):
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        def union(a,b):
            parentA = find(a)
            parentB = find(b)
            if parentA == parentB:
                return False

            if rank[parentA] >= rank[parentB]:
                parent[parentB] = parentA
                rank[parentA] += rank[parentB]
            else: 
                parent[parentA] = parentB
                rank[parentB] += rank[parentA]
            return True

        count = n
        for a,b in edges:
            if union(a,b):
                count-=1

        return count
            
        