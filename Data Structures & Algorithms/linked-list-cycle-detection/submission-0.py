# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow=node1=head
        fast=node2=head
        while fast and fast.next:
            slow=node1.next
            node1=node1.next
            
            fast=node2.next.next
            node2=node2.next.next
            if slow==fast and fast is not None:
                return True
                 
        return False

            