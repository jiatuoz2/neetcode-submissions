class WordDictionary:
    class trieNode:
        def __init__(self): 
            self.val = ""
            self.children = [None] * 26
            self.isWord = False

    def __init__(self):
        self.trie = self.trieNode()
        self.height = 0 

    def addWord(self, word: str) -> None:
        current = self.trie
        for char in word: 
            order = ord(char) - ord("a")
            if current.children[order] == None:
                current.children[order] = self.trieNode()

            current = current.children[order]
            current.val = char
        current.isWord = True
        self.height = max(self.height, len(word))

    def search(self, word: str) -> bool:
        if len(word) > self.height:
            return False
        def searchHelper(index: int, current: trieNode): 
            if index == len(word):
                return current.isWord
            
            result = False
            if word[index] == ".":
                for i in range(26): 
                    if current.children[i] == None: 
                        continue
                    result = result or searchHelper(index + 1, current.children[i])
                    if result:
                        break
            else:
                order = ord(word[index]) - ord("a")
                if current.children[order] != None: 
                    result = result or searchHelper(index + 1, current.children[order])
            
            return result
            
        return searchHelper(0, self.trie)
