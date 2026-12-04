class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k=k
        self.nums=nums
        heapq.heapify(self.nums)
        while(len(self.nums))>self.k:
            heapq.heappop(self.nums)
        
    def add(self, val: int) -> int:
        self.val=val
        heapq.heappush(self.nums,self.val)
        if len(self.nums)>self.k:
            heapq.heappop(self.nums)
        return self.nums[0]
