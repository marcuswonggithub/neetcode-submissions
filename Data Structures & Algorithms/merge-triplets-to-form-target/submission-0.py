class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        check = [False] * 3

        x, y, z = target

        for a, b, c in triplets:
            print(a,b,c)
            print(x,y,z)
            if a > x or b > y or c > z:
                continue
            if a == x:
                check[0] = True
            if b == y:
                check[1] = True
            if c == z:
                check[2] = True
            print(check)
            if check == [True, True, True]:
                return True
        return False

