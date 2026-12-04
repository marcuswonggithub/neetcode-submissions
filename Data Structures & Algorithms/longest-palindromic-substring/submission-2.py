class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxcount=0
        longest=''

        def helper(l,r):
            nonlocal longest
            nonlocal maxcount
            while(l>=0 and r<len(s) and s[l]==s[r]):
                length=r-l+1
                if length>maxcount:
                    maxcount=length
                    longest=s[l:r+1]
                l-=1
                r+=1
        for i in range (len(s)):
            l=i
            r=i
            helper(l,r)
            l=i
            r=i+1
            helper(l,r)
        return longest