# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node,maxval):
            if not node:
                return 0
            maxval=max(maxval,node.val)
            res=dfs(node.left,maxval)+dfs(node.right,maxval)
            if node.val>=maxval:
                return res+1
            
            else: 
                return res
        return dfs(root,root.val)
