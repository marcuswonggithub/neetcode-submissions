class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = defaultdict(list)
        for i in range (n):
            for j in range(i+1,n):
                d = abs(points[i][0] - points[j][0]) + abs(points[i][1]
                -points[j][1])
                adj[i].append([d,j])
                adj[j].append([d,i])
      
        
        minheap = []
        minheap.extend(adj[0])
        heapq.heapify(minheap)
        visit = set()
        visit.add(0)
        count = 0
        while(minheap and len(visit)!=n):
            d,p = heapq.heappop(minheap)
            if p not in visit:
                visit.add(p)
                count += d
                for d2,p2 in adj[p]:
                    if p2 not in visit:
                        heapq.heappush(minheap,[d2,p2])
        return count







            


        