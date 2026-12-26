class Node:

    def __init__(self):
        self.children = {}
        self.end = False


class WordDictionary:

    def __init__(self):
        self.root = Node()


    def addWord(self, word: str) -> None:
        cur = self.root
        for s in word:
            if s not in cur.children:
                cur.children[s] = Node()
            cur = cur.children[s] 
        cur.end = True      
     

    def search(self, word: str) -> bool:

        def dfs(i, cur):
            if i==len(word):
                return cur.end
            if word[i] == ".":
                for node in cur.children.values():
                    if dfs(i+1, node):
                        return True
                return False
            else:
                if word[i] not in cur.children:
                    return False
                return dfs(i+1, cur.children[word[i]])

        return dfs(0, self.root)
        
        
