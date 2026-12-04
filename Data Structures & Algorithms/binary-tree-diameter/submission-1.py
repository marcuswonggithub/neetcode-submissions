# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import defaultdict, deque

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        graph = defaultdict(list)

        # Build undirected graph
        def build(node):
            if not node:
                return

            if node.left:
                graph[node].append(node.left)
                graph[node.left].append(node)

            if node.right:
                graph[node].append(node.right)
                graph[node.right].append(node)

            build(node.left)
            build(node.right)

        build(root)

        def bfs(start):
            q = deque([(start, 0)])
            visited = {start}

            farthest_node = start
            max_dist = 0

            while q:
                node, dist = q.popleft()

                if dist > max_dist:
                    max_dist = dist
                    farthest_node = node

                for nei in graph[node]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append((nei, dist + 1))

            return farthest_node, max_dist

        # First BFS
        farthest, _ = bfs(root)

        # Second BFS
        _, diameter = bfs(farthest)

        return diameter