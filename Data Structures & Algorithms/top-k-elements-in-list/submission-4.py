class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = count.get(n,0)+1
        
        count_list = [[] for i in range(len(nums)+1)]

        for key,value in count.items():
            count_list[value].append(key)

        res = []
        counter = 0
        for i in range(len(count_list)-1,-1,-1):
            for n in count_list[i]:
                res.append(n)
                counter +=1
                if counter == k:
                    return res

        

            