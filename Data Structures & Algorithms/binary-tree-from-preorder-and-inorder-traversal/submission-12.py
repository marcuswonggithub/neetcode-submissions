# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        mp = {}

        for index, node in enumerate(inorder):
            mp[node] = index

        i = -1
        def dfs(lower, upper):

            if lower > upper:
                return None
            nonlocal i
            i += 1
            node_val = preorder[i]
            cur = TreeNode(node_val)
            mid = mp[node_val]

            cur.left = dfs(lower, mid-1)
            cur.right = dfs(mid+1, upper)

            return cur
        return dfs(0, len(inorder)-1)









        