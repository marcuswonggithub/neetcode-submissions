class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r=max(piles)
        l=1
        while l<r:
            k=l+(r-l)//2
            time=0
            for i in piles:
                time+=math.ceil(i/k)
            if h>=time:
                r = k
            else:
                l = k+1
            
        return l

