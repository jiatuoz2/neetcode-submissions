class WordDictionary:
    class trieNode:
        def __init__(self): 
            self.val = ""
            self.children = {}
            self.isWord = False

    def __init__(self):
        self.trie = self.trieNode()

    def addWord(self, word: str) -> None:
        current = self.trie
        for char in word: 
            order = ord(char) - ord("a")
            if order not in current.children.keys():
                current.children[order] = self.trieNode() 
            current = current.children[order]
            current.val = char
        current.isWord = True

    def search(self, word: str) -> bool:
        def searchHelper(index: int, current: trieNode): 
            if index == len(word):
                return current.isWord
            
            result = False
            if word[index] == ".":
                for i in range(26): 
                    if i not in current.children.keys(): 
                        continue
                    result = result or searchHelper(index + 1, current.children[i])
                    if result:
                        break
            else:
                order = ord(word[index]) - ord("a")
                if order in current.children.keys(): 
                    result = result or searchHelper(index + 1, current.children[order])
            
            return result
            
        return searchHelper(0, self.trie)
