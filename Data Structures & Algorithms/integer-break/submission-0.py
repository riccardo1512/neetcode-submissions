class Solution:
    def integerBreak(self, n: int) -> int:
        dp = {}

        def dfs(rem):
            if rem < 0:
                return 0
            if rem == 0:
                return 1
            
            if rem in dp:
                return dp[rem]

            res = 1
            for j in range(1, rem):
                if rem - j < 0:
                    break
                res = max(res, j * (rem - j), j * dfs(rem - j))
            
            dp[rem] = res
            return dp[rem]
        return dfs(n)