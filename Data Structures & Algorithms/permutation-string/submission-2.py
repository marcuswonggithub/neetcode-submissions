class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        
        def countword(word):
            count=[0]*26
            for i in word:
                count[ord(i)-ord("a")]+=1
            return count
        
        s1count=countword(s1)
        window=countword(s2[0:len(s1)])

        if s1count==window:
            return True

        for i in range(len(s1),len(s2)):
            window[ord(s2[i])-ord("a")]+=1
            l=i-len(s1)
            window[ord(s2[l])-ord("a")]-=1
            if window==s1count:
                return True
        return False
        