# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(big,node):
            if node is None:
                return 0
            
            value=1 if big <= node.val else 0
            big=max(big,node.val)
            res=value+dfs(big,node.left)+dfs(big,node.right)

            return res
        return dfs(root.val,root)