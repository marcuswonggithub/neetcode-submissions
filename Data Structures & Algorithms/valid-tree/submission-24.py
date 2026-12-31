class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        parent = [i for i in range (n)]
        rank = [1] * n

        # if len(edges)+1 != n:
        #     return False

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


        for a,b in edges:
            if not union(a,b):
                print(rank)
                return False

        if n not in rank:
            return False
        return True



