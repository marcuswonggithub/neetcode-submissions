# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter=0
        def dfs(root):
            nonlocal diameter

            if root is None:
                return 0

            lefth = dfs(root.left)
            righth = dfs(root.right)

            updated = lefth+righth
            diameter = max(diameter,updated)
            return max(lefth,righth)+1




        dfs(root)

        return diameter
        