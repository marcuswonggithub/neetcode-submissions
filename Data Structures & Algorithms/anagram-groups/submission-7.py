class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp=defaultdict(list)
        for word in strs:
            count=[0]*26
            for s in word:
                count[ord(s)-ord("a")]+=1
            mp[tuple(count)].append(word)
        return list(mp.values())