class TrieNode():

    def __init__(self):
        self.children = {}
        self.is_word = False

class Trie():

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word : str):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True

    def searchWord(self, word : str) -> bool:
        cur = self.root
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return cur.is_word


class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        trie = Trie()
        for w in dictionary:
            trie.addWord(w)

        dp = {}

        def dfs(i):
            if i >= len(s):
                return 0

            if i in dp:
                return dp[i]

            skip = 1 + dfs(i + 1)

            take = len(s) - i

            cur = trie.root
            for j in range(i, len(s)):
                if s[j] not in cur.children:
                    break
                cur = cur.children[s[j]]
                
                if cur.is_word:
                    take = min(take, dfs(j + 1))
                

            dp[i] = min(take, skip)
            return dp[i]

        return dfs(0)
        