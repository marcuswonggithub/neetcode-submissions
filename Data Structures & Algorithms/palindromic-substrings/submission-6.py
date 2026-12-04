class Solution:
    def countSubstrings(self, s: str) -> int:
        count=0

        def helper(l,r):
            nonlocal count
            while(l>=0 and r<len(s) and s[l]==s[r]):
                count+=1
                l-=1
                r+=1
        for i in range (len(s)):
            l=i
            r=i
            helper(l,r)
            l=i
            r=i+1
            helper(l,r)
        return count