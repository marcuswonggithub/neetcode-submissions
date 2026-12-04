class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        def check3(s):
            count=[0]*26
            for i in s:
                count[ord(i)-ord('a')]+=1
            return count

        counts1=check3(s1)
        window=check3(s2[:len(s1)])
        if counts1==window:
            return True
        l=0
        for r in range(len(s1),len(s2)):
            window[ord(s2[r])-ord('a')]+=1

            window[ord(s2[l])-ord('a')]-=1
            l+=1
            if window==counts1:
                return True
            
        return False