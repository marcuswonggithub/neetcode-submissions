class TimeMap:

    def __init__(self):
        self.store=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value,timestamp))

    def get(self, key: str, timestamp: int) -> str:
        res=""
        l=0
        r=len(self.store.get(key,[]))-1
        while l<=r:
            m=l+(r-l)//2
            if self.store[key][m][1]<=timestamp:
                res=self.store[key][m][0]
                l=m+1
            else:
                r=m-1
        return res

