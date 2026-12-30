# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        cur1 = l1
        cur2 = l2
        Dummy = ListNode()
        Dummy.val = 0
        CurSum = ListNode()
        Dummy.next = CurSum

        carry = 0
        while(cur1 or cur2 or carry):
            CurSum.next = ListNode()
            CurSum = CurSum.next
            
            val1 = 0 if cur1 is None else cur1.val
            val2 = 0 if cur2 is None else cur2.val

            total = val1 + val2 + carry

            if total < 10:
                CurSum.val = total
                carry = 0

            else:
                CurSum.val = total - 10
                carry = 1

            
            if cur1:
                cur1 = cur1.next
            if cur2:
                cur2 = cur2.next
        return Dummy.next.next


                
        