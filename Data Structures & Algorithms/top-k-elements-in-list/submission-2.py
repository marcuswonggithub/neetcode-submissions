class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp={}
        for i in nums:
            mp[i]=1+mp.get(i,0)

        freq=[[] for _ in range(len(nums)+1)]

        for value,count in mp.items():
            freq[count].append(value)
        
        res=[]
        for i in range(len(freq)-1,-1,-1):
            for r in freq[i]:
                res.append(r)
                if len(res)==k:
                    return res
