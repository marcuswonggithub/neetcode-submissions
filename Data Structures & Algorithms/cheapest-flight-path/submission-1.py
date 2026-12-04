class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        flightstore=[float("inf")]*n
        flightstore[src]=0
        n=k+1
        while(n>0):
            tmp=flightstore.copy()
            for s,d,p in flights:   
                if flightstore[s]==float("inf"):
                    continue
                price=flightstore[s]+p
                if price<tmp[d]:
                    tmp[d]=price
            n-=1
            flightstore=tmp
        return -1 if flightstore[dst]==float("inf") else flightstore[dst]

            