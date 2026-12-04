class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for num in nums:
            count[num]=1+count.get(num,0)
        storage=[[] for _ in range(len(nums)+1)]
        for key,value in count.items():
            storage[value].append(key)

        res=[]

        for i in range(len(storage)-1,0,-1):
            res.extend(storage[i])
            if len(res)>=k:
                return res