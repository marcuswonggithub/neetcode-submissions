"""
# Definition for a Node.
class Node:, Never
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        NodetoCopy = {}

        cur = head
        while(cur != None):
            new = Node(cur.val)
            NodetoCopy[cur] = new
            cur = cur.next      

        cur = head
        while(cur != None):
            if cur.next == None:
                NodetoCopy[cur].next = None
            else:
                NodetoCopy[cur].next = NodetoCopy[cur.next]
            if cur.random == None:
                NodetoCopy[cur].random = None
            else:
                NodetoCopy[cur].random = NodetoCopy[cur.random]
            cur = cur.next
        
        return NodetoCopy[head] if head is not None else None