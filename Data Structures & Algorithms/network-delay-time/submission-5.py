class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visit=set()
        time=0
        tracker={i:[] for i in range (n+1)}
        for u,v,t in times:
            tracker[u].append([t,v])
     
        minheap=[[0,k]]
        heapq.heapify(minheap)
        

        while minheap:
            t,v = heapq.heappop(minheap)
            if v in visit:
                continue
            visit.add(v)
            time=t
            for a,b in tracker[v]:
                if b not in visit:
                    heapq.heappush(minheap,[a+time,b])
        return time if len(visit)==n else -1


