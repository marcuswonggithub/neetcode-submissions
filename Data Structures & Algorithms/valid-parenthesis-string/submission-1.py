class Solution:
    def checkValidString(self, s: str) -> bool:
        leftmin = 0
        leftmax = 0
        for i in s:
            if i == "(":
                leftmin +=1
                leftmax +=1
            if i == ")":
                leftmax -=1
                leftmin = max(0, leftmin-1)
            if i == "*":
                leftmax +=1
                leftmin = max(0, leftmin-1)
            if leftmax < 0:
                return False
        
        return leftmin == 0
