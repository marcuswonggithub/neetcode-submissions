class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        premap = defaultdict(list)
        for course,pre in prerequisites:
            premap[course].append(pre)
        print(premap)

        taken = set()
        visit = set()
        res = []

        def dfs(i):
            if i in visit:
                return False
            if premap[i] == []:
                if i not in taken:
                    taken.add(i)
                    res.append(i)
                    return True

            visit.add(i)
            for pre in premap[i]:
                if not dfs(pre):
                    return False
            
            visit.remove(i)
            premap[i] = []
            if i not in taken:
                taken.add(i)
                res.append(i)
            return True
            
        

        for i in range (numCourses):
            if not dfs(i):
                return []
        return res
        