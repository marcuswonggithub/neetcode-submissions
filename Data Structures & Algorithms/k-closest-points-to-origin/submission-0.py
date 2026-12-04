class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap=[]
        res=[]
        for i,r in points:
            d=i**2+r**2
            minheap.append([d,i,r])
        heapq.heapify(minheap)
        
        while(k>0):
            d,i,r=heapq.heappop(minheap)
            res.append([i,r])
            k-=1

        return res