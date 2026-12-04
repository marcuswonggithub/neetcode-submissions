class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1+count.get(num,0)
        
        table = [[] for i in range(len(nums)+1)]

        for key, value in count.items():
            table[value].append(key)
        
        res=[]
        
        for i in range(len(nums),0,-1):
            for num in table[i]:
                res.append(num)
                if len(res)==k :
                    return res

            