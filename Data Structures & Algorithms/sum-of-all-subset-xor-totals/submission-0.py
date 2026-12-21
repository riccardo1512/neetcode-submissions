class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res = 0
        cur = []

        def dfs(i):
            nonlocal res
            
            xorr = 0
            for n in cur:
                xorr ^= n
            res += xorr

            for j in range(i, len(nums)):
                cur.append(nums[j])
                dfs(j + 1)
                cur.pop()
        dfs(0)
        return res

        