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
            d,x,y =heapq.heappop(minheap)
            res.append([x,y])
            k-=1
        return res


