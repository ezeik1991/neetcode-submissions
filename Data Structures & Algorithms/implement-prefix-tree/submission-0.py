class TreeNode:
    def __init__(self):
        self.children = [None] * 26
        self.is_final = False

class PrefixTree:

    def __init__(self):
        self.root = TreeNode()

    def insert(self, word: str) -> None:
        root = self.root
        for c in word:
            i = ord(c) - ord("a")
            if not root.children[i]:
                root.children[i] = TreeNode()
            root = root.children[i]
        root.is_final = True

    def search(self, word: str) -> bool:
        root = self.root
        for c in word:
            i = ord(c) - ord("a")
            if root.children[i] == None:
                return False
            root = root.children[i]
        return root.is_final == True

    def startsWith(self, prefix: str) -> bool:
        root = self.root
        for c in prefix:
            i = ord(c) - ord("a")
            if root.children[i] == None:
                return False
            root = root.children[i]
        return True
        