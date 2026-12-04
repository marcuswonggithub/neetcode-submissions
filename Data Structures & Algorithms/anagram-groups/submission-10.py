class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        contain = defaultdict(list)

        for word in strs:
            seen = [0]*26
            for s in word:
                seen[ord(s)-ord("a")]+=1
            tuple_seen = tuple(seen)
            contain[tuple_seen].append(word)
       
        result = list(contain.values())

        return result

            
        