class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        res=[]
        pair=list(zip(position,speed))
        pair.sort(reverse=True)

        for i in pair:
            time=(target-i[0])/i[1]
            res.append(time)
            if len(res)>=2 and res[-2]>=res[-1]:
                res.pop()
        return len(res)