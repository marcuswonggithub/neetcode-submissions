class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        openclose={")":"(", "]":"[","}":"{"}
        for e in s:
            if e in openclose:
                if stack and stack[-1]==openclose[e]:
                    stack.pop()
                else:
                    return False
            else: 
                stack.append(e)

        if not stack:
            return True
        else:
            return False



        