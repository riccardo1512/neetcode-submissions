class Solution:
    def decodeString(self, s: str) -> str:
        s = "1[" + s + "]"

        i = 0
        def dfs():
            nonlocal i

            res = []
            k = 0
            while i < len(s):
                if s[i].isdigit():
                    k = k * 10 + int(s[i])
                    i += 1
                elif s[i] == '[':
                    i += 1
                    inner = dfs()
                    res.append(inner * k)
                    k = 0
                elif s[i] == ']':
                    i += 1
                    return ''.join(res)
                else:
                    res.append(s[i])
                    i += 1

            return ''.join(res)
        
        return dfs()