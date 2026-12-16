from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        columns = len(grid[0])
        INF = 2**31 - 1
        q = deque()

        def check(r, c, distance):
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= columns
                or grid[r][c] != INF
            ):
                return

            grid[r][c] = distance
            q.append([r, c])

        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == 0:
                    q.append([r, c])

        distance = 1

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                check(r + 1, c, distance)
                check(r - 1, c, distance)
                check(r, c + 1, distance)
                check(r, c - 1, distance)

            distance += 1