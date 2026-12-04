class Node:
    def __init__(self,key,val):
        self.val=val
        self.key=key
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap=capacity        
        self.cache={}
        self.left=Node(0,0)
        self.right=Node(0,0)
        self.left.next=self.right
        self.right.prev=self.left
    def get(self, key: int) -> int:
        if key in self.cache:
            node=self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            del self.cache[key]
            
        node=Node(key,value)
        self.insert(node)
        self.cache[key]=node
        if len(self.cache)>self.cap:
            node_rm=self.left.next
            self.remove(node_rm)
            del self.cache[node_rm.key]
        
    def remove(self,node):
        prev=node.prev
        nxt=node.next
        prev.next=nxt
        nxt.prev=prev
    def insert(self,node):
        prev=self.right.prev
        nxt=self.right
        prev.next=node
        node.next=nxt
        nxt.prev=node
        node.prev=prev
        