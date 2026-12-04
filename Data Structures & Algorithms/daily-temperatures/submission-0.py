class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res=[0]* len(temperatures)
        stack=[]
        days=[]
        for i,r in enumerate (temperatures):
            days.append((i,r))
        
        for i in range(len(days)):
            tmp=days[i][1]
            while(stack and stack[-1][1]<tmp):
                daysince=i-stack[-1][0]
                res[stack[-1][0]]=daysince
                stack.pop()
            stack.append(days[i])

        return res
