class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap=[]
        res=[]
        count=0
        for x,y in points:
            dist=x**2+y**2
            minheap.append([dist,x,y])
        
        heapq.heapify(minheap)

        while count<k:
            val=heapq.heappop(minheap)
            res.append([val[1],val[2]])
            count+=1
        return res


