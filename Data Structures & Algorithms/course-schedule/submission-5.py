class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        premap = defaultdict(list)
        for course, pre in prerequisites:
            premap[course].append(pre)

        visit = set()

        def dfs(i):
            if i in visit:
                return False
            if premap[i] == []:
                return True
            
            visit.add(i)

            for pre in premap[i]:
                if not dfs(pre):
                    return False
            visit.remove(i)
            premap[i] = []
            return True
        
        for i in range (numCourses):
            if not dfs(i):
                return False
        return True


    
        