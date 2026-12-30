class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        mp = {}
        for i, a in enumerate(s):
            mp[a] = i
        res = []
        cursize = 0
        end = 0
        for i, a in enumerate(s):
            last = mp[a]
            if last > end:
                end = last
            if i <= end:
                cursize +=1
            if i == end:
                res.append(cursize)
                cursize = 0
        return res
            
            


            
        