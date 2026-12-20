class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        count = {}
        for c in s1:
            count[c] = count.get(c, 0) + 1

        need = len(count)
        matched = 0

        l = 0
        for r in range(len(s2)):
            if s2[r] in count:
                count[s2[r]] -= 1
                if count[s2[r]] == 0:
                    matched += 1

            while r - l + 1 > len(s1):
                if s2[l] in count:
                    if not count[s2[l]]:
                        matched -= 1
                    count[s2[l]] += 1
                l += 1

            if matched == need:
                return True

        return False
            