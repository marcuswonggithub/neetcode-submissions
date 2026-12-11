class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count={}
        for i in tasks:
            count[i]=1+count.get(i,0)

        maxheap=[]

        for val in count.values():
            maxheap.append(-val)
        
        heapq.heapify(maxheap)
        q=deque()
        time=0
        while maxheap or q:
            time+=1
            if not maxheap:
                time=q[0][1]
            if q:
                if q[0][1]==time:
                    l,r=q.popleft()
                    heapq.heappush(maxheap,l)
            
            if maxheap:
                task=heapq.heappop(maxheap)
                if task<-1:
                    q.append([task+1,time+n+1])
            
           
               
        return time
