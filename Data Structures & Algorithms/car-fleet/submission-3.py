class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        res=[]
        pair=list(zip(position,speed))
        pair.sort(reverse=True)

        for p,s in pair:
            time=(target-p)/s
            if not res or time>res[-1]:
                res.append(time)
        return len(res)