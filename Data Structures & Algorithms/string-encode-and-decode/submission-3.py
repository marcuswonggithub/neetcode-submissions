class Solution:

    def encode(self, strs: List[str]) -> str:
        inp = []
        for s in strs:
            inp.append(str(len(s)))
            inp.append("#")
            inp.append(s)
        return "".join(inp)



    def decode(self, s: str) -> List[str]:
        i=0
        res=[]
        j=i
        while(i<len(s)):
          
            while(s[j]!="#"):
                j+=1
            length=s[i:j]
            i=j+1
            j=i+int(length)
            word=s[i:j]
            res.append(word)
            i=j
        return res