class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Step 1: Insert copied nodes
        cur = head
        while cur:
            copy = Node(cur.val)
            copy.next = cur.next
            cur.next = copy
            cur = copy.next

        # Step 2: Copy random pointers
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next

        # Step 3: Separate the lists
        cur = head
        copyHead = head.next

        while cur:
            copy = cur.next
            cur.next = cur.next.next

            if copy.next:
                copy.next = copy.next.next

            cur = cur.next

        return copyHead