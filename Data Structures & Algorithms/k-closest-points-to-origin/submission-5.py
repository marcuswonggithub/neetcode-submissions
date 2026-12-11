class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap=[]
        res=[]
        for x,y in points:
            d=x**2+y**2
            minheap.append([d,x,y])
        heapq.heapify(minheap)

        print(minheap)
        
        while k>0:
            data=heapq.heappop(minheap)
            res.append([data[1],data[2]])
            k-=1
        return res



