from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)

        maxheap = [-frequency for frequency in count.values()]
        heapq.heapify(maxheap)

        q = deque()  # [remaining_count, available_time]
        time = 0

        while maxheap or q:
            # Release tasks whose cooldown is finished
            while q and q[0][1] <= time:
                remaining, _ = q.popleft()
                heapq.heappush(maxheap, remaining)

            if maxheap:
                remaining = heapq.heappop(maxheap)
                time += 1

                if remaining < -1:
                    q.append((remaining + 1, time + n))
            else:
                # Jump directly to the next available task
                time = q[0][1]

        return time