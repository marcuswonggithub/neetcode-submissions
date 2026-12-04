class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            table = [0]*26
            for ch in s:
                table[ord(ch)-ord('a')]+=1
            res[tuple(table)].append(s)
        return list(res.values()) 
        
