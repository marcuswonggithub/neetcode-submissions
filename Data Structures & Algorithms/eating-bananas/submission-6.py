class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r=max(piles)
        l=1
        mintime=0
        while l<=r:
            k=l+(r-l)//2
            time=0
            for i in piles:
                time+=math.ceil(i/k)
            if h>=time:
                mintime=k
                r=k-1
            if h<time:
                l=k+1
            
        return mintime

