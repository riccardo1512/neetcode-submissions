class Solution:
    def numSquares(self, n: int) -> int:
        dp = {}

        def dfs(rem):
            if rem < 0:
                return float("inf")

            if rem == 0:
                return 0

            if rem in dp:
                return dp[rem]

            res = float("inf")
            for i in range(1, int(rem ** 0.5) + 1):
                square = i * i
                res = min(res, 1 + dfs(rem - square))

            dp[rem] = res
            return res

        return dfs(n)
        