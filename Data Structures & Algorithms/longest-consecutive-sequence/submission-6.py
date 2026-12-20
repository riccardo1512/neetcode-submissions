class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        for n in nums:
            s.add(n)

        res = 0
        for n in nums:
            if n - 1 not in s:
                length = 1
                while n + length in s:
                    length += 1
                res = max(res, length)
        return res
        