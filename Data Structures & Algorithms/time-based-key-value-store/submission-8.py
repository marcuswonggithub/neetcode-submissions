class TimeMap:

    def __init__(self):
        self.store=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        contain = self.store[key]
        l, r = 0, len(contain)  # r is one past the last index

        while l < r:
            m = (l + r) // 2

            if contain[m][0] <= timestamp:
                l = m + 1  # valid; look for a later timestamp
            else:
                r = m      # too large; this could be the first one

        # l is the index of the first timestamp > timestamp
        return contain[l - 1][1] if l > 0 else ""
    
