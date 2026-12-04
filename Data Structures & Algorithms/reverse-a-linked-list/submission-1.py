# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        newHead = None
        curr = head

        while curr:
            new_node = ListNode(curr.val)   # create new node

            new_node.next = newHead         # insert at front
            newHead = new_node

            curr = curr.next

        return newHead