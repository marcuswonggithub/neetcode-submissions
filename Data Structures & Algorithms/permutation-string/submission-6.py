class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        def counter(s):
            count=[0]*26
            for i in s:
                count[ord(i)-ord("a")]+=1
            return count

        s1Count=counter(s1)
        s2Count=counter(s2[0:len(s1)])
        if s2Count==s1Count:
            return True

        for i in range(len(s1),len(s2)):
            s2Count[ord(s2[i])-ord("a")]+=1
            s2Count[ord(s2[i-len(s1)])-ord("a")]-=1
            print(s2Count)
            print(s1Count)
            if s2Count==s1Count:
                return True

        return False 