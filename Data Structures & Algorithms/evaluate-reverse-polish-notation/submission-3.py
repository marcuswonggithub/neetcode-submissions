class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        holder=[]
        for i in tokens:
            if i=="+":
                res=holder.pop()+holder.pop()
                holder.append(res)
            elif i=="-":
                a=holder.pop()
                b=holder.pop()
                holder.append(b-a)
            elif i=="*":
                res=holder.pop()*holder.pop()
                holder.append(res)
            elif i=="/":
                a=holder.pop()
                b=holder.pop()
                holder.append(int(b/a))
            else: 
                holder.append(int(i))
            

        return holder.pop()