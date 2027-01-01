class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c : set() for w in words for c in w}
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            l1, l2 = len(w1), len(w2)

            minLen = min(l1, l2)
            if l1 > l2 and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break


        visited = {} # True = inPath, False = visited
        def dfs(node):
            if node in visited:
                return visited[node]

            visited[node] = True

            for nei in adj[node]:
                if dfs(nei):
                    return True

            visited[node] = False
            res.append(node)
            return False


        res = []
        for c in adj:
            if dfs(c):
                return ""

        return ''.join(reversed(res))
        