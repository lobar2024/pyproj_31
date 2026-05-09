class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children: return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children: return []
            node = node.children[ch]
        return self._collect(node, prefix)

    def _collect(self, node, prefix):
        result = [prefix] if node.is_end else []
        for ch, child in node.children.items():
            result += self._collect(child, prefix + ch)
        return result

if __name__ == "__main__":
    t = Trie()
    for w in ["apple","app","application","apply","apt","banana"]:
        t.insert(w)

    print(t.search("app"))        # True
    print(t.search("ap"))         # False
    print(t.starts_with("ap
