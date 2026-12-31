class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for string in strs:
            res.append(str(len(string)))
            res.append("#")
            res.append(string)
        result = "".join(res)
        return result


    def decode(self, s: str) -> List[str]:

        j = 0
        res = []
        while(j < len(s)):
            i = j
            while(s[j] != "#"):
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            word = s[i:j]
            res.append(word)
        return res



