class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}

        for task in tasks:
            count[task] = 1 + count.get(task, 0)

        maxheap = []

        for val in count.values():
            maxheap.append(-val)

        heapq.heapify(maxheap)

        q = deque()
        time = 0

        while maxheap or q:
            time += 1

            if maxheap:
                task = heapq.heappop(maxheap)

                if task + 1 < 0:
                    q.append([task + 1, time + n])

            if q and q[0][1] == time:
                task, readyTime = q.popleft()
                heapq.heappush(maxheap, task)

        return time