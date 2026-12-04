class Node:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap=capacity
        self.cache={}
        self.left=Node(0,0)
        self.right=Node(0,0)
        self.left.next=self.right
        self.right.prev=self.left

    def insert(self,node):
        prev=self.right.prev
        nxt=self.right
        prev.next=node
        node.next=nxt
        nxt.prev=node
        node.prev=prev


    def remove(self,node):
        prev=node.prev
        nxt=node.next
        prev.next=node.next
        nxt.prev=node.prev


    def get(self, key: int) -> int:
        if key in self.cache:
            val=self.cache[key].val
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache)>self.cap:
            removed=self.left.next
            rkey=removed.key
            self.remove(removed)
            del self.cache[rkey]


