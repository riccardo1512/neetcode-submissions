class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dp = {}
        
        def dfs(i, group):
            if i == n:
                return 0 if group == 0 else float("inf")

            if group == 0:
                return float("inf")

            if (i, group) in dp:
                return dp[(i, group)]

            cur_sum = 0
            res = float("inf")
            for j in range(i, n - group + 1):
                cur_sum += nums[j]
                res = min(res, max(cur_sum, dfs(j + 1, group - 1)))
            
            dp[(i, group)] = res
            return res

        return dfs(0, k)

        