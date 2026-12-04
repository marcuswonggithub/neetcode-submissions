class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        maxheap=[]

        for i in count.values():
            maxheap.append(-i)
        
        heapq.heapify(maxheap)
        q=deque()
        time=0

        while maxheap or q:
            time+=1
            if maxheap:
                val=heapq.heappop(maxheap)+1
                if val<0:
                    q.append([val,time+n])
            if q and q[0][1]==time:
                val=q.popleft()[0]
                heapq.heappush(maxheap,val)
        
        return time
                

                
