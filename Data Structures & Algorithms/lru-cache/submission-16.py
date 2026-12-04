class Node:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.next=None
        self.prev=None


class LRUCache:

    def __init__(self, capacity: int):
        self.cache={}
        self.cap=capacity
        self.left=Node(0,0)
        self.right=Node(0,0)

        self.left.next=self.right
        self.right.prev=self.left

    def insert(self,node):
        nxt=self.right
        pre=nxt.prev
        pre.next=node
        node.next=nxt
        nxt.prev=node
        node.prev=pre

    def remove(self,node):
        pre=node.prev
        nxt=node.next
        pre.next=nxt
        nxt.prev=pre



    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        newnode=Node(key,value)
        self.cache[key]=newnode
        self.insert(newnode)
        if len(self.cache)>self.cap:
            LU=self.left.next
            self.remove(LU)
            del self.cache[LU.key] 
