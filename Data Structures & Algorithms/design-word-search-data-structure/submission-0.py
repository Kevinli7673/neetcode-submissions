class Tries:
    def __init__(self):
        self.wordCount = 0
        self.children = [None] * 26


class WordDictionary:

    def __init__(self):
        self.tree = Tries()

    def addWord(self, word: str) -> None:
        temp = self.tree
        for c in word:
            idx = ord(c) - ord('a')
            if temp.children[idx] is None:
                temp.children[idx] = Tries()
            temp = temp.children[idx]
        temp.wordCount += 1

    def search(self, word: str) -> bool:

        def dfs(i, node):
            temp = node

            for j in range(i, len(word)):
                if word[j] == '.':
                    for child in temp.children:
                        if child is not None and dfs(j + 1, child):
                            return True
                    return False
                else:
                    idx = ord(word[j]) - ord('a')
                    if temp.children[idx] is None:
                        return False
                    temp = temp.children[idx]

            return temp.wordCount > 0

        return dfs(0, self.tree)

        
        

        

