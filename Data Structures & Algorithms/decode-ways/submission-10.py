class Solution:
    def numDecodings(self, s: str) -> int:
        
        slen = len(s)
        ways = [1] * (slen+1)
    
        for i in range (slen-1,-1,-1):
            res = 0
            if s[i] != "0":
                res += ways[i+1]
            if i!=slen-1 and (s[i] == "1" or (s[i] == "2" and s[i+1] in "0123456")):
                res += ways[i+2]
            ways[i] = res
        print(ways)
        return ways[0]
            


