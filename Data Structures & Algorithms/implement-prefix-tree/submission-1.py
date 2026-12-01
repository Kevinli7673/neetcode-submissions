class tries:
    def __init__(self):
        self.wordCount = 0
        self.children = [None] * 26

class PrefixTree:

    def __init__(self):
        self.tree = tries()

    def insert(self, word: str) -> None:
        temp = self.tree
        for i in range(len(word)):
            if temp.children[ord(word[i]) - ord('a')] == None:
                temp.children[ord(word[i]) - ord('a')] = tries()
            temp = temp.children[ord(word[i]) - ord('a')]
        
        temp.wordCount += 1    

    def search(self, word: str) -> bool:
        temp = self.tree
        for i in range(len(word)):
            if not temp.children[ord(word[i]) - ord('a')]:
                return False
            temp = temp.children[ord(word[i]) - ord('a')];
        
        return temp.wordCount > 0

    def startsWith(self, prefix: str) -> bool:
        temp = self.tree
        for i in range(len(prefix)):
            if not temp.children[ord(prefix[i]) - ord('a')]:
                return False
            temp = temp.children[ord(prefix[i]) - ord('a')];
        
        return True


        