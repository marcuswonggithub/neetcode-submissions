class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=[]
        count=defaultdict(list)

        for word in strs:
            countlist=[0]*26
            for s in word:
                countlist[ord(s)-ord("a")]+=1
            count[tuple(countlist)].append(word)
        
        for v in count.values():
            res.append(v)
        return res