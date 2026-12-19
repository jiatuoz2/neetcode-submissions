class WordDictionary:
    class trieNode:
        def __init__(self): 
            self.val = ""
            self.children = None
            self.isWord = False

    def __init__(self):
        self.trie = self.trieNode()
        self.trie.children = defaultdict(self.trieNode)

    def addWord(self, word: str) -> None:
        current = self.trie
        for char in word: 
            order = ord(char) - ord("a")
            current = current.children[order]
            current.val = char
            if current.children == None:
                current.children = defaultdict(self.trieNode)

        current.isWord = True

    def search(self, word: str) -> bool:
        def searchHelper(index: int, current: trieNode): 
            if current != self.trie and current.val == "":
                return False

            if index == len(word):
                return current.isWord
            
            result = False
            if word[index] == ".":
                for i in range(26): 
                    result = result or searchHelper(index + 1, current.children[i])
                    if result:
                        break
            else:
                order = ord(word[index]) - ord("a")
                result = result or searchHelper(index + 1, current.children[order])
            
            return result
            
        return searchHelper(0, self.trie)
