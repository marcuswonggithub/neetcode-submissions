# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q=deque()
        q.append(root)
        res=[]
        while q:
            sub=[]
            for i in range (len(q)):
                node=q.popleft()
                if node:
                    q.append(node.left)
                    q.append(node.right)
                    sub.append(node.val)
            if sub:
                res.append(sub)
        return res