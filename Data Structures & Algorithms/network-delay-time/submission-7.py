class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dest = defaultdict(list)

        for u,v,t in times:
            dest[u].append([t,v])
    
        minheap = []
        minheap.append([0,k])
        heapq.heapify(minheap)
        visit = set()

        time = 0
        while(minheap):
            t,v = heapq.heappop(minheap)
            if v in visit:
                continue
            time = t
            visit.add(v)
            for a,b in dest[v]:
                if b not in visit:
                    heapq.heappush(minheap,[a+t,b])
        
        return time if len(visit) == n else -1

                   
                





