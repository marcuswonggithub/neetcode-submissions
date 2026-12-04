"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldtoCopy={}

        def dfs(node):
            if node in oldtoCopy:
                return oldtoCopy[node]
            copy=Node(node.val)
            oldtoCopy[node]=copy


            for i in node.neighbors:
                oldtoCopy[node].neighbors.append(dfs(i))
            return oldtoCopy[node]
        
        return dfs(node) if node else None
             

            
            




        dfs(node)