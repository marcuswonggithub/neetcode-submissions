class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count={}
        for i in tasks:
            count[i]=1+count.get(i,0)
        
        maxheap=[]
        for i in count.values():
            maxheap.append(-i)
        
        heapq.heapify(maxheap)
        q=deque()
        time=0
        while maxheap or q:
            time+=1
            if maxheap:
                value=heapq.heappop(maxheap)
                if value<-1:
                    q.append([value+1,time+n])
            if q:
                if q[0][1]==time:
                    store=q.popleft()
                    heapq.heappush(maxheap,store[0])
        return time


