class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap=[-s for s in stones]

        heapq.heapify(maxheap)

        while len(maxheap)>1:
            a=heapq.heappop(maxheap)
            b=heapq.heappop(maxheap)

            if b>a: 
                heapq.heappush(maxheap,a-b)
            
        return 0 if not maxheap else -maxheap[0]
        

