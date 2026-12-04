class Solution:
    def isPalindrome(self, s: str) -> bool:
        result=''.join(c.lower() for c in s if c.isalnum())
        reverse=result[::-1]
        resultmap={c:i for i,c in enumerate(result)}
        reversemap={c:i for i,c in enumerate(reverse)}
        return (resultmap==reversemap)