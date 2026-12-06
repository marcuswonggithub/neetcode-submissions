class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity 
        self.cache = {}
        self.left = Node(0,0)
        self.right = Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, node):
        previous = self.right.prev
        previous.next = node
        node.next = self.right
        self.right.prev = node
        node.prev = previous

    def delete(self, node):
        nxt = node.next
        previous = node.prev
        previous.next = nxt
        nxt.prev = previous


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.delete(node)
        self.insert(node)
        return node.value

        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            del_node = self.cache[key]
            self.delete(del_node)

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)
        if len(self.cache) > self.cap:
            del_node = self.left.next
            self.delete(del_node)
            del self.cache[del_node.key]

        
