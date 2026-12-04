# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack=[]
        cur=root
        count=1

        while True:
            while(cur):
                stack.append(cur)
                cur=cur.left
            cur=stack.pop()
            if k==count:
                return cur.val
            count+=1

            cur=cur.right
        

