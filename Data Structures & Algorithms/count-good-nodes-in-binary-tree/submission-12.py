# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(maxval, node):
            if node is None:
                return 0

            if node.val >= maxval:
                count = 1
            else:
                count = 0
            
            maxval = max(maxval, node.val)

            return count + dfs(maxval, node.left) + dfs(maxval, node.right)

        return dfs(root.val, root)
            
        
        
        