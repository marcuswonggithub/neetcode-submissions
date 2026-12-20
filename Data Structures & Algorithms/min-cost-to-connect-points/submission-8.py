class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        pointLen = len(points)
        shortest = [float('inf')] * pointLen
        edges = pointLen-1
        connected = [False] * pointLen
        connected[0] = True

        connection = 0
        cur = 0
        res = 0

        while (connection < edges):
            nextnode = -1
            for i in range(pointLen):
                if connected[i] == True:
                    continue
                x,y = points[i]
                x2, y2 = points[cur]
                d = abs(x-x2) + abs(y-y2)
                shortest[i] = min(shortest[i], d)

                if nextnode == -1 or shortest[i] < shortest[nextnode]:
                    nextnode = i
            cur = nextnode
            connection +=1
            connected[cur] = True
            res += shortest[cur]
        
        return res
        


                



