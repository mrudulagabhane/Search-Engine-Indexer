class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.word = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.word = word
        
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word 
    
    def get_suggestions(self, prefix, max_results=5):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        results = []
        self._dfs(node, results, max_results)
        return results

    def _dfs(self, node, results, max_results):
        if len(results) >= max_results:
            return
        if node.is_end_of_word:
            results.append(node.word)
        for child in node.children.values():
            self._dfs(child, results, max_results)