class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        
        while(n>1):
            new=0
            for i in str(n):
                new+=(int(i)**2)
            if new == 1:
                return True
            if new in seen:
                return False
            seen.add(new)
            n=new
        return True



