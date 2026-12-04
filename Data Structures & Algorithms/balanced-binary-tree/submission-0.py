# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        Accept = True

        def check(root):
            nonlocal Accept
            
            if root is None:
                return 0
        

            lefth = check(root.left)
            righth = check(root.right)

            if lefth-righth > 1:
                Accept = False
            if righth-lefth > 1:
                Accept = False
            
            return max(lefth,righth)+1
            
        check(root)
        return Accept
