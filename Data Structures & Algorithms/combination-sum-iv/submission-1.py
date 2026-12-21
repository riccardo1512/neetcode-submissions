class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        res = 0
        nums.sort()
        dp = {}

        def dfs(cur_sum):
            if cur_sum > target:
                return 0
            if cur_sum == target:
                return 1

            if cur_sum in dp:
                return dp[cur_sum]

            res = 0
            for n in nums:
                res += dfs(cur_sum + n)
            dp[cur_sum] = res

            return dp[cur_sum]

        return dfs(0)

            
        