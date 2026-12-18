class Node:
    def __init__(self):
        self.next={}
        self.last=False


class PrefixTree:

    def __init__(self):
        self.tree = Node()

    def insert(self, word: str) -> None:
        search = self.tree
        for w in word:
            if w in search.next:
                search = search.next[w]
            else:
                search.next[w] = Node()
                search = search.next[w]
        search.last = True
            
        


    def search(self, word: str) -> bool:
        search = self.tree
        for w in word:
            if w in search.next:
                search = search.next[w]
            else:
                return False
        return search.last
        

    def startsWith(self, prefix: str) -> bool:
        search = self.tree
        for w in prefix:
            if w in search.next:
                search = search.next[w]
            else:
                return False
        return True
        
        