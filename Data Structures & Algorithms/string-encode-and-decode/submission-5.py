class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += str(len(s)) + '#' + s
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []

        l = r = 0
        while r < len(s):
            if s[r] == '#':
                length = int(s[l : r])
                l = r + 1

                res.append(s[l : l + length])
                l = r = l + length
            else:    
                r += 1

        return res