class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        res = 0
        nums.sort()
        dp = {}

        def dfs(rem):
            if rem == 0:
                return 1
            if rem in dp:
                return dp[rem]

            res = 0
            for n in nums:
                if rem - n < 0:
                    break
                res += dfs(rem - n)
            
            dp[rem] = res
            return dp[rem]

        return dfs(target)

            
        