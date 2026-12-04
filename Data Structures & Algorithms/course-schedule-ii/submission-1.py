class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        premap={i:[] for i in range (numCourses)}
        for course,pre in prerequisites:
            premap[course].append(pre)
        loop=set()
        visit=set()
        res=[]

        def dfs(course):
            if course in loop:
                return False
            if course in visit:
                return True
            loop.add(course)
            for c in premap[course]:
                if not dfs(c):
                    return False
            loop.remove(course)
            visit.add(course)
            res.append(course)
            return True
        
        for i in range (numCourses):
            if not dfs(i):
                return []
        return res
        


            

            