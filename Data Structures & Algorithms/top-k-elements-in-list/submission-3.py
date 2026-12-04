class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        res=[]
        for i in nums:
            count[i]=1+count.get(i,0)

        index=[[]for i in range(len(nums)+1)]
        
        for key,value in count.items():
            index[value].append(key)
        
        for i in range(len(index)-1,-1,-1):
            for v in index[i]:
                res.append(v)
                if len(res)==k:
                    return res
                