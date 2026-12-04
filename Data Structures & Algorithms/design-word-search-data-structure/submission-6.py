class Node:

    def __init__(self):
        self.children={}
        self.last=False

class WordDictionary:

    def __init__(self):
        self.root=Node()
        

    def addWord(self, word: str) -> None:
        cur=self.root
        for c in word:
            if c not in cur.children:
                cur.children[c]=Node()
            cur=cur.children[c]
        cur.last=True

    def search(self, word: str) -> bool:

        def dfs(node,j):
            cur=node
            for i in range (j,len(word)):

                if word[i]==".":
                    for child in cur.children.values():
                        if dfs(child,i+1):
                            return True
                    return False
    
                if word[i] not in cur.children:
                    return False
                cur=cur.children[word[i]]
            return cur.last
        
        return dfs(self.root,0)
