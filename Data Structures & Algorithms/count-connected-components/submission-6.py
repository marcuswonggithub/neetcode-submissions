class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent=[i for i in range(n)]
        rank=[1 for i in range(n)]
        count=n
        def find(node):
            while(node!=parent[node]):
                parent[node]=parent[parent[node]]
                node=parent[node]
            return node

        def merge(n1,n2):
            p1=find(n1)
            p2=find(n2)
            if p1==p2:
                return False
            if rank[p1]>=rank[p2]:
                parent[p2]=p1
                rank[p1]+=rank[p2]
                return True
            else:
                parent[p1]=p2
                rank[p2]+=rank[p1]
                return True
        for n1,n2 in edges:
            if merge(n1,n2):
                count-=1
        return count

            