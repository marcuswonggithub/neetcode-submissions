# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(cur, smallest, biggest):
            if cur == None:
                return True

            if cur.val <= smallest or cur.val >= biggest:
                return False

            return dfs(cur.left, smallest, cur.val) and dfs(cur.right, cur.val, biggest)

    
        return dfs(root, float("-inf"), float("inf"))

        

        