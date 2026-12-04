class TimeMap:

    def __init__(self):
        self.store=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        contain=self.store[key]
        if not contain:
            return ""

        l=0
        r=len(contain)-1
        res=""
        while l<=r:
            m=l+(r-l)//2
            num=contain[m][0]
            if num==timestamp:
                return contain[m][1]
            if num<timestamp:
                res=contain[m][1]
                l=m+1
            if timestamp<num:
                r=m-1
        return res
        
