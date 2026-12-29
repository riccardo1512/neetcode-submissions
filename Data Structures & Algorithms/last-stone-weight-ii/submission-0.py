class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total_sum = sum(stones)
        target = total_sum // 2
        
        dp = {}
        def dfs(i, cur_sum):
            if cur_sum >= target or i >= len(stones):
                return abs(cur_sum - (total_sum - cur_sum))

            if (i, cur_sum) in dp:
                return dp[(i, cur_sum)]

            take = dfs(i + 1, cur_sum + stones[i])
            skip = dfs(i + 1, cur_sum)

            res = min(take, skip)
            dp[(i, cur_sum)] = res
            return res
        
        return dfs(0, 0)