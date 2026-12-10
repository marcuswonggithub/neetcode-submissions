class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        maxf=0
        mp={}
        longest=0

        for r in range (len(s)):
            mp[s[r]] = 1 + mp.get(s[r],0)
            maxf = max(maxf, mp[s[r]])

            if r-l+1-maxf > k :
                mp[s[l]]-=1
                l+=1
            longest = max(longest, r-l+1)
        
        return longest



