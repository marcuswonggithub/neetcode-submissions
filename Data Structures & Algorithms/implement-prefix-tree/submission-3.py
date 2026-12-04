class Node:
    def __init__(self):
        self.next={}
        self.last=False

class PrefixTree:

    def __init__(self):
        self.root=Node()


    def insert(self, word: str) -> None:
        cur=self.root
        for s in word:
            if s not in cur.next:
                cur.next[s]=Node()
            cur=cur.next[s]
        cur.last=True

    def search(self, word: str) -> bool:
        cur=self.root
        for s in word:
            if s not in cur.next:
                return False
            cur=cur.next[s]
        return cur.last
        
    def startsWith(self, prefix: str) -> bool:
        cur=self.root
        for s in prefix:
            if s not in cur.next:
                return False
            cur=cur.next[s]
        return True
        