# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(cur,maxv):
            if cur==None:
                return 0
            if cur.val>=maxv:
                count=1
            else:
                count=0
            maxv=max(cur.val,maxv)

            return count+dfs(cur.left,maxv)+dfs(cur.right,maxv)

        return dfs(root,root.val)

