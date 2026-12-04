class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sort_s=sorted(s)
        sort_t=sorted(t)

        for i in range(len(s)):
            if sort_s[i]!=sort_t[i]:
                return False
        return True




        
        