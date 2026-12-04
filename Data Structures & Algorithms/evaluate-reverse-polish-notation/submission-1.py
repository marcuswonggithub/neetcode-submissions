class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res=[]

        for i in tokens:
            if i=="+":
                val=res.pop()+res.pop()
                res.append(val)
            elif i=="-":
                a=res.pop()
                b=res.pop()
                res.append(b-a)
            elif i=="*":
                val=res.pop()*res.pop()
                res.append(val)
            elif i=="/":
                a=res.pop()
                b=res.pop()
                res.append(int(b/a))
            
            else:
                res.append(int(i))
        
        return res.pop()


