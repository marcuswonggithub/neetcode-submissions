class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        visit=set()
        distanceMap={i:[] for i in range (len(points))}
        for p in range (len(points)):
            for p2 in range(p+1,len(points)):
                x,y=points[p]
                x2,y2=points[p2]
                dist=abs(x2-x)+abs(y2-y)
                distanceMap[p].append([dist,p2])
                distanceMap[p2].append([dist,p])
        minheap=[[0,0]]
        cost=0
        while len(visit)<len(points):
            d,p=heapq.heappop(minheap)
            if p in visit:
                continue
            visit.add(p)
            cost+=d
            for a,b in distanceMap[p]:
                if b not in visit:
                    heapq.heappush(minheap,[a,b])
        return cost





        